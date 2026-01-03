"""
End-to-end test for Knowledge Graph pipeline
Run with:
    python -m tests.test_kg_pipeline
"""

from app.document_loader import load_documents
from app.chunk_sentence import sentence_chunk
from app.chunk_llm import llm_semantic_chunk
from app.extract_facts import extract_fact
from app.ingest_graph import ingest_fact
from app.db import get_conn
from app.config import GRAPH_NAME


def test_document_loading():
    docs = load_documents()
    print(f"[TEST] Documents loaded: {len(docs)}")
    assert len(docs) > 0


def test_chunking_pipeline():
    docs = load_documents()
    sentences = sentence_chunk(docs[0])
    chunks = llm_semantic_chunk(sentences)

    print(f"[TEST] Sentences: {sentences}")
    print(f"[TEST] LLM Chunks: {chunks}")

    assert len(chunks) > 0
    return chunks


def test_fact_extraction(chunks):
    facts = []
    for c in chunks:
        fact = extract_fact(c)
        print(f"[TEST] Extracted fact: {fact}")
        if fact:
            facts.append(fact)

    assert len(facts) > 0
    return facts


def test_ingestion(facts):
    for f in facts:
        ingest_fact(f)
    print("[TEST] Facts ingested into graph")


def test_single_hop_query():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"""
                SELECT * FROM cypher('{GRAPH_NAME}'::name, $$
                  MATCH (a)-[r]->(b)
                  RETURN a.name, type(r), b.name
                $$) AS (src text, rel text, tgt text);
                """
            )
            rows = cur.fetchall()
            print("[TEST] Single-hop results:")
            for r in rows:
                print("   ", r)

            assert len(rows) > 0


def test_multi_hop_query():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"""
                SELECT * FROM cypher('{GRAPH_NAME}'::name, $$
                  MATCH p = (a)-[*1..3]->(b)
                  RETURN p
                $$) AS (path agtype);
                """
            )
            rows = cur.fetchall()
            print("[TEST] Multi-hop paths:")
            for r in rows:
                print("   ", r)

            assert len(rows) > 0


if __name__ == "__main__":
    print("\n=== RUNNING KG PIPELINE TESTS ===\n")

    test_document_loading()
    chunks = test_chunking_pipeline()
    facts = test_fact_extraction(chunks)
    test_ingestion(facts)
    test_single_hop_query()
    test_multi_hop_query()

    print("\n🎉 ALL TESTS PASSED 🎉")
