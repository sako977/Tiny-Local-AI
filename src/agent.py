import os
import sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_base_path():
    # If running as a PyInstaller EXE
    if hasattr(sys, "_MEIPASS"):
        return sys._MEIPASS
    # If running as normal Python script
    return os.path.dirname(os.path.abspath(__file__))

BASE_PATH = get_base_path()
FILES_PATH = os.path.join(BASE_PATH, "files")

if not os.path.exists(FILES_PATH):
    raise RuntimeError(f"'files' directory not found at {FILES_PATH}")

documents = []
sources = []

for fn in os.listdir(FILES_PATH):
    path = os.path.join(FILES_PATH, fn)
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    documents.append(line)
                    sources.append(fn)

vectorizer = TfidfVectorizer(stop_words="english")
doc_vectors = vectorizer.fit_transform(documents)

def ask(question, top_k=3):
    q_vec = vectorizer.transform([question])
    similarities = cosine_similarity(q_vec, doc_vectors)[0]
    ranked = similarities.argsort()[::-1][:top_k]

    results = []
    for i in ranked:
        results.append((sources[i], documents[i], float(similarities[i])))
    return results

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('Usage: agent.exe "your question"')
        sys.exit(1)

    q = " ".join(sys.argv[1:])
    results = ask(q)

    for src, text, score in results:
        print(f"[{src}] ({score:.3f}) {text}")