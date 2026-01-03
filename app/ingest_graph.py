import logging
from app.db import get_conn
from app.config import GRAPH_NAME

logger = logging.getLogger("kg")

def ingest_fact(fact: dict):
    cypher_sql = f"""
    SELECT * FROM cypher('{GRAPH_NAME}'::name, $$
      MERGE (a:Entity {{name: "{fact["source"]}", type: "{fact["source_type"]}"}})
      MERGE (b:Entity {{name: "{fact["target"]}", type: "{fact["target_type"]}"}})
      MERGE (a)-[:{fact["relation"]}]->(b)
    $$) AS (v agtype);
    """

    logger.info("📥 Inserting into graph")

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(cypher_sql)
            conn.commit()

    logger.info("📌 Graph insert successful")
