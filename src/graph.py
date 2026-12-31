"""Neo4j에 합성 이벤트를 재생한다. 배치별 키로 서로 다른 실습을 격리한다."""
from neo4j import GraphDatabase


def verify(password):
    """같은 경로를 두 번 재생하고, 회수 배치와 무관한 지점이 섞이지 않는지 확인한다."""
    events=[("농장","B1-A","카페",101),("농장","B1-A","카페",102),
            ("공장","P1-A","식당",201)]
    with GraphDatabase.driver("bolt://graph:7687",auth=("neo4j",password)) as driver:
        with driver.session() as session:
            for _ in range(2):
                session.run("""
                  UNWIND $events AS row
                  MERGE (a:Producer {name:row[0]})
                  MERGE (b:Lot {code:row[1]})
                  MERGE (c:Store {name:row[2]})
                  MERGE (d:Sale {store:row[2],no:row[3]})
                  MERGE (a)-[:MADE]->(b)
                  MERGE (b)-[:SENT]->(c)
                  MERGE (b)-[:USED_IN]->(d)
                  MERGE (c)-[:SOLD]->(d)
                  """,events=events).consume()
            hits=session.run("""
                MATCH (p:Producer)-[:MADE]->(b:Lot {code:$code})-[:USED_IN]->(d:Sale)
                MATCH (b)-[:SENT]->(s:Store)-[:SOLD]->(d)
                RETURN p.name,s.name,d.no ORDER BY d.no
                """,code="B1-A").values()
            assert hits==[["농장","카페",101],["농장","카페",102]]
            print("LOT 재생과 영향 주문 2건 확인")
