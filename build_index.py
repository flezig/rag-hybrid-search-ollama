import os, re, pathlib, hashlib
from tqdm import tqdm
from sentence_transformers import SentenceTransformer
import numpy as np
import orjson
from markdown_it import MarkdownIt

#   Конфигурация путей и параметров
DATA_DIR = "data/wiki"
OUT_DIR = "indices"
EMB_MODEL = "intfloat/multilingual-e5-small" #эмбеддер
CHUNK_SIZE = 1200
CHUNK_OVERLAP = 200
MIN_CHUNK = 300
BATCH_SIZE = 64

md = MarkdownIt()

# чтение md файлов
def read_md_files(root):
    for p in pathlib.Path(root).rglob("*.md"):
        yield p

# Разрезаем текст на чанки
def extract_text_blocks(md_text):

    text = md_text.replace("\r\n", "\n")
    sections = re.split(r"(?m)(?=^#{1,6}\s+)", text)
    for sec in sections:
        sec = sec.strip()
        if not sec:
            continue
        start = 0
        n = len(sec)
        while start < n:
            end = min(n, start + CHUNK_SIZE)
            chunk = sec[start:end].strip()
            if len(chunk) >= MIN_CHUNK:
                yield clean_text(chunk)
            if end == n:
                break
            start = end - CHUNK_OVERLAP

def clean_text(text: str) -> str:
    # убираем артефакты вроде getItems
    text = re.sub(r"\bgetItems\b", "", text, flags=re.IGNORECASE)
    # убираем HTML-теги
    text = re.sub(r"<[^>]+>", "", text)
    # убираем лишние пробелы
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()

def load_markdown(path):
    raw = path.read_text(encoding="utf-8", errors="ignore")
    return clean_text(raw)

# Разбиваем документ на чанки
def chunk_doc(path):
    text = load_markdown(path)
    for chunk in extract_text_blocks(text):
        yield chunk

# идентификатор чанка
def uid(text, path):
    h = hashlib.sha1()
    h.update(path.encode("utf-8"))
    h.update(b"\n")
    h.update(text.encode("utf-8"))
    return h.hexdigest()[:16]

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    model = SentenceTransformer(EMB_MODEL, device="cpu")  # модель
    texts, metas = [], []
    print(f"Сканирую {DATA_DIR} ...")
    files = list(read_md_files(DATA_DIR))
    # пробегаемся по всем файлам
    for fp in tqdm(files, desc="Файлы"):
        for chunk in chunk_doc(fp):
            texts.append(chunk)
            metas.append({
                "id": uid(chunk, str(fp)),
                "source": str(fp.relative_to(DATA_DIR)),
                "length": len(chunk)
            })
    if not texts:
        print("Нет текстов для индекса. Проверь DATA_DIR.")
        return
    # эмбеддинги
    print(f"Встраиваю {len(texts)} чанков ...")
    passages = [f"passage: {t}" for t in texts]
    embs = model.encode(
        passages,
        batch_size=BATCH_SIZE,
        convert_to_numpy=True,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    # сохраняем только numpy + jsonl
    np.save(os.path.join(OUT_DIR, "embeddings.npy"), embs)
    with open(os.path.join(OUT_DIR, "meta.jsonl"), "wb") as f:
        for m, t in zip(metas, texts):
            rec = {"meta": m, "text": t}
            f.write(orjson.dumps(rec))
            f.write(b"\n")
    print("Готово: embeddings.npy, meta.jsonl")

if __name__ == "__main__":
    main()
