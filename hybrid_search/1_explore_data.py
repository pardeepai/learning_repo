from pathlib import Path
import pandas as pd
import bm25s

# Base path to the data folder
data_dir = Path(__file__).parent.parent.parent / "data"

# Join specific file names to the base path
corpus = pd.read_parquet(data_dir / "corpus.parquet")
queries= pd.read_parquet(data_dir / "queries.parquet")
qrels= pd.read_parquet(data_dir / "qrels.parquet")

print('corpus')
print(corpus['text'].iloc[0])
print()
print('queries')
print(queries['text'].iloc[0])
print()
print('qrels')
print(qrels.iloc[0])


#Step 2: Filter the queries to only include the test queries
get_qrels=qrels['query-id']
#check its type
type_query_id=get_qrels.dtype
#convert query-id into string
get_qrels=set(get_qrels.astype(str))
#now check the type again
type_query_id_after_conversion=type(get_qrels)
#Step 3: Inspect one query and its relevant docs
test_queries=queries[queries['_id'].isin(get_qrels)]
print(f"Queries (test, with qrels): {len(test_queries)}")
query=test_queries.iloc[0]
print('_id',query['_id'])
print('text',query['text'])
relevant=qrels['query-id'].astype(str)==str(query['_id'])
print('relevant',relevant)
relevant_docs=qrels[relevant]
print(f"Relevant docs for query {query['_id']}: {len(relevant_docs)}")
print(relevant_docs)