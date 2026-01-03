from app.logger import setup_logger
from app.document_loader import load_documents
from app.chunk_sentence import sentence_chunk
from app.chunk_llm import llm_semantic_chunk
from app.extract_facts import extract_fact
from app.ingest_graph import ingest_fact

logger = setup_logger()

def run():
    logger.info("🚀 Starting Knowledge Graph ingestion pipeline")

    documents = load_documents()
    logger.info(f"📄 Loaded {len(documents)} documents")

    for doc_idx, doc in enumerate(documents, start=1):
        logger.info(f"📘 Processing document {doc_idx}")

        sentences = sentence_chunk(doc)
        logger.info(f"✂️ Sentence chunks: {len(sentences)}")

        chunks = llm_semantic_chunk(sentences)
        logger.info(f"🧠 LLM semantic chunks: {len(chunks)}")

        for chunk_idx, chunk in enumerate(chunks, start=1):
            logger.info(f"🔍 Extracting fact from chunk {chunk_idx}: {chunk}")

            fact = extract_fact(chunk)

            if not fact:
                logger.warning("⚠️ No fact extracted, skipping")
                continue

            logger.info(f"🧩 Extracted fact: {fact}")

            ingest_fact(fact)
            logger.info("✅ Fact ingested into Knowledge Graph")

    logger.info("🎉 Knowledge Graph ingestion completed")

if __name__ == "__main__":
    run()
