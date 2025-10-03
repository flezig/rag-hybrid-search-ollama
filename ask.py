import os
import sys
import json
import re
import numpy as np
import requests
from sentence_transformers import SentenceTransformer
from rich import print
from rank_bm25 import BM25Okapi

# --- Конфигурация ---
IND_DIR   = "indices"
EMB_MODEL = "intfloat/multilingual-e5-small"
TOP_K     = 6

# Настройки Ollama
OLLAMA_URL   = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "gemma:7b-instruct")


TOKEN_RX = re.compile(r"[A-Za-zА-Яа-яёЁ0-9_]+", re.UNICODE)
def tokenize(s: str):
    return TOKEN_RX.findall((s or "").lower())

def rrf_fuse(ranks_list, k=6, K=60): #RRF объединяет BM25 и dense
    scores = {}
    for ranks in ranks_list:
        for doc_id, r in ranks.items():
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (K + r)
    return [doc for doc, _ in sorted(scores.items(), key=lambda x: x[1], reverse=True)][:k]

# --- Индекс ---
def load_index():
    "Загружаем готовые эмбеддинги и метаданные"
    embs = np.load(os.path.join(IND_DIR, "embeddings.npy"))
    metas, texts = [], []
    with open(os.path.join(IND_DIR, "meta.jsonl"), "r", encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            metas.append(rec["meta"])
            texts.append(rec["text"])
    return embs, metas, texts

# Промпт
def build_messages(user_q, ctx_items):
    sys_prompt = (
        "Ты — ассистент по курсу Сетевые видеотехнологии. "
        "Отвечай только на русском языке. "
        "Формат ответа: один цельный обзац без Markdown-разметки и списков. "
        "Пиши в учебно-научном стиле, развернуто и последовательно. "
        "Опирайся только на предоставленный контекст. "
        "Если информации недостаточно — честно скажи, чего не хватает. "
        "Игнорируй технические артефакты и мусор."
    )

    ctx_blocks = []
    for i, it in enumerate(ctx_items, 1):
        ctx_blocks.append(
            f"[DOC {i}] source: {it['meta']['source']} "
            f"(chars={it['meta']['length']})\n{it['text']}"
        )

    user_prompt = (
        f"Вопрос: {user_q}\n\n"
        f"Контекст:\n" + "\n\n".join(ctx_blocks) + "\n\n"
        "Инструкции:\n"
        "- Составь полный ответ как один связный абзац.\n"
        "- Не используй списки и заголовки.\n"
        "- Переписывай определения из контекста максимально дословно.\n"
        "- Не придумывай новых терминов.\n"
        "- В конце добавь список [источников] в формате: source путь к md.\n"
    )

    return [
        {"role": "system", "content": sys_prompt},
        {"role": "user",   "content": user_prompt},
    ]

# Вызов Ollama
def call_ollama(messages, num_predict=512, temperature=0.0):
    url = f"{OLLAMA_URL}/api/chat"
    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "options": {"temperature": temperature, "num_predict": num_predict},
        "stream": False,
    }
    r = requests.post(url, json=payload, timeout=600)
    r.raise_for_status()
    data = r.json()
    if "message" in data and "content" in data["message"]:
        return data["message"]["content"]
    if "choices" in data:
        return data["choices"][0]["message"]["content"]
    return str(data)

# Самопроверка
def ask_then_verify(messages):
    draft = call_ollama(messages, num_predict=512, temperature=0.0).strip()
    verify = messages + [
        {"role": "assistant", "content": draft},
        {"role": "user", "content":
         ("Проверь свой ответ на логические противоречия относительно Контекста. "
          "Если правило выведено неверно (например, об общем увеличении или уменьшении), "
          "перепиши ответ корректно одним абзацем. Не добавляй фактов вне Контекста.")}
    ]
    final = call_ollama(verify, num_predict=512, temperature=0.0).strip()
    return final

# --- Главная ---
def main():
    if len(sys.argv) < 2:
        print("[bold red]Использование:[/bold red] python ask.py \"текст вопроса\"")
        sys.exit(1)

    query = sys.argv[1]

    print("[green]Загружаю индекс...[/green]")
    embs, metas, texts = load_index()

    print("[green]Готовлю embedding запроса...[/green]")
    model = SentenceTransformer(EMB_MODEL)
    q_emb = model.encode([f"query: {query}"], convert_to_numpy=True, normalize_embeddings=True)

    # поиск dense + BM25 с RRF
    print("[green]Ищу релевантные чанки (dense + BM25, RRF)...[/green]")
    dense_scores = (q_emb @ embs.T).ravel()

    # Подготовка BM25
    bm25_corpus = [tokenize(t) for t in texts]
    bm25 = BM25Okapi(bm25_corpus)

    bm25_query  = tokenize(query)
    bm25_scores = bm25.get_scores(bm25_query)

    # формируем большие пулы кандидатов из обоих источников
    k_pool = min(max(TOP_K * 10, 60), len(texts))

    dense_pool   = np.argpartition(-dense_scores, k_pool-1)[:k_pool]
    dense_ranked = dense_pool[np.argsort(-dense_scores[dense_pool])]
    dense_ranks  = {int(i): r for r, i in enumerate(dense_ranked)}

    bm25_pool   = np.argpartition(-bm25_scores, k_pool-1)[:k_pool]
    bm25_ranked = bm25_pool[np.argsort(-bm25_scores[bm25_pool])]
    bm25_ranks  = {int(i): r for r, i in enumerate(bm25_ranked)}

    # RRF-слияние ранжировок
    idx_sorted = rrf_fuse([dense_ranks, bm25_ranks], k=TOP_K)
    scores     = dense_scores  # для логов используем dense как "score"

    ctx = [
        {"meta": metas[i], "text": texts[i], "score": float(scores[i])}
        for i in idx_sorted
    ]

    print("[green]Формирую сообщения и вызываю Ollama...[/green]")
    messages = build_messages(query, ctx)
    answer = ask_then_verify(messages)

    print("\n" + "=" * 80 + "\n[bold]Ответ:[/bold]\n")
    print(answer.strip())

    print("\n[bold]Источник(и):[/bold]")
    for c in ctx:
        print(f"- {c['meta']['source']} (score={c['score']:.3f})")

if __name__ == "__main__":
    main()
