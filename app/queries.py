def single_hop(entity: str) -> str:
    return f'''
    MATCH (a:Entity {{name: "{entity}"}})-[r]->(b)
    RETURN a.name, type(r), b.name
    '''

def multi_hop(entity: str) -> str:
    return f'''
    MATCH p = (a:Entity {{name: "{entity}"}})-[*1..3]->(b)
    RETURN p
    '''
