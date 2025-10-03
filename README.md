# RAG Hybrid (Dense + BM25 + RRF) с Ollama

Этот проект реализует Retrieval-Augmented Generation (RAG): документы в формате Markdown разбиваются на чанки, для них строятся эмбеддинги, затем выполняется гибридный поиск (Dense + BM25) с объединением через Reciprocal Rank Fusion (RRF), и релевантный контекст передаётся в LLM через Ollama для генерации ответа.

## Эмбеддер и модель
Для построения эмбеддингов выбран `intfloat/multilingual-e5-small`- компактная мультиязычная модель, которая хорошо работает с русским и английским текстом, обеспечивая баланс между скоростью и качеством
Для генерации ответа используется предложенная `gemma:7b-instruct` через Ollama

##  Требования
- Python 3.9 – 3.11  
- Установленный [Ollama](https://ollama.ai/)  
- Поддержка интернета для загрузки модели и эмбеддера при первом запуске


## Запуск проекта

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Установка Ollama
https://ollama.com/

```bash
ollama pull gemma:7b-instruct
```

### 3. Запуск Ollama
Откройте отдельное окно терминала и запустите модель. Окно необходимо держать открытым

```bash
ollama run gemma:7b-instruct
```

### 4. Запуск скрипта

В другом окне (после запуска Ollama) задайте вопрос	

```bash
python ask.py "Микрофон граничного слоя"
```

В папке `indices/` уже лежит готовый индекс (`embeddings.npy` и `meta.jsonl`), поэтому вы можете сразу перейти к запуску `ask.py`.  

Однако, если вы хотите **пересобрать индекс с нуля** (например, после изменения базы в `data/wiki/` или для проверки процесса построения эмбеддингов), запустите:  

```bash
python build_index.py
```


##  Структура проекта

ask.py - основной скрипт: поиск + генерация ответа через Ollama

build_index.py - построение эмбеддингов и индекса по .md файлам

requirements.txt - список зависимостей

indices/ - готовый индекс (embeddings.npy и meta.jsonl)

data/wiki/ - база исходных Markdown-документов

README.md - инструкция по запуску и описание проекта.

## Используемые технологии

SentenceTransformers (intfloat/multilingual-e5-small) - построение эмбеддингов

BM25 (rank-bm25) - лексический поиск

RRF (Reciprocal Rank Fusion) - объединение результатов поиска.

Ollama (модель gemma:7b-instruct) - генерация ответа.

Вспомогательные библиотеки: numpy, requests, rich, tqdm, orjson, markdown-it-py.


