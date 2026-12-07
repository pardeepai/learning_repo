from pathlib import Path
import pandas as pd
import bm25s

# Base path to the data folder
data_dir = Path(__file__).parent.parent.parent / "data"
#to store Bm25 index
bm25_index_dir = data_dir / "bm25_index"
# Join specific file names to the base path
corpus = pd.read_parquet(data_dir / "corpus.parquet")
queries=pd.read_parquet(data_dir / "queries.parquet")
qrels=pd.read_parquet(data_dir / "qrels.parquet")

#Extract the 'text' and '_id' columns as lists
doc_ids=corpus['_id'].tolist()
doc_texts=corpus['text'].tolist()
print(f"Indexing {len(doc_texts)} documents with BM25...")

#bm25s.tokenize lowercases, strips punctuation, and removes English stopwords.
# The result is a Tokenized object that you hand straight to BM25.index().
tokenized_docs=bm25s.tokenize(doc_texts,stopwords='en')
print(tokenized_docs.ids[:2])
print(list(tokenized_docs.vocab.items())[:10])
#create a BM25 object can perform keyword search over the indexed documents. The BM25 object is initialized with default parameters k1=1.5 and b=0.75, which control the term frequency saturation and document length normalization, respectively.
retriever = bm25s.BM25()
#add tokenized documents to the BM25 index
retriever.index(tokenized_docs)
print(retriever)
# Save the index plus the doc_ids in matching order, so we can map back later.
bm25_index_dir.mkdir(parents=True, exist_ok=True)
retriever.save(str(bm25_index_dir))
(bm25_index_dir / "doc_ids.txt").write_text("\n".join(doc_ids))

# Step 4: Run a query
def search_bm25(query: str, k: int = 10) -> list[tuple[str, float]]:
    """Return the top-k (doc_id, score) pairs for a query."""
    query_tokens = bm25s.tokenize([query], stopwords="en")
    indices, scores = retriever.retrieve(query_tokens, k=k)
    # indices[0] is a numpy array of integer positions in doc_ids.
    print('indices',indices[0].tolist())
    print('scores',scores)
    return [
        (doc_ids[i], float(scores[0][j])) for j, i in enumerate(indices[0].tolist())
    ]

if __name__ == "__main__":
    query = "Where should I park my rainy-day fund?"
    print(f"\nQuery: {query}\n")
    for i, (doc_id, score) in enumerate(search_bm25(query, k=5), 1):
        text = corpus.loc[corpus["_id"] == doc_id, "text"].iloc[0]
        print(f"{i}. [{score:6.2f}] {doc_id}  {text[:80]}")