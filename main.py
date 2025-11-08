from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from collections import defaultdict, deque

app = FastAPI()

# Add CORS middleware to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Node(BaseModel):
    id: str
    type: str
    position: Dict[str, float]
    data: Dict[str, Any] = {}
    width: Optional[int] = None
    height: Optional[int] = None
    
    class Config:
        # Allow extra fields that might be present in ReactFlow nodes
        extra = 'allow'

class Edge(BaseModel):
    id: Optional[str] = None
    source: str
    target: str
    sourceHandle: Optional[str] = None
    targetHandle: Optional[str] = None
    type: Optional[str] = None  # Edge type from ReactFlow
    animated: Optional[bool] = None
    style: Optional[Dict[str, Any]] = None
    markerEnd: Optional[Dict[str, Any]] = None
    
    class Config:
        # Allow fields to be optional and handle extra fields
        extra = 'allow'

class PipelineRequest(BaseModel):
    nodes: List[Node]
    edges: List[Edge]

@app.get('/')
def read_root():
    return {'Ping': 'Pong'}

def is_dag(nodes: List[Node], edges: List[Edge]) -> bool:
    """
    Check if the graph formed by nodes and edges is a Directed Acyclic Graph (DAG).
    Uses topological sort algorithm: if we can't complete topological sort, there's a cycle.
    
    A graph with no edges is considered a DAG.
    An empty graph is considered a DAG.
    """
    # If no nodes, it's a DAG
    if not nodes:
        return True
    
    # If no edges, it's a DAG (disconnected nodes)
    if not edges:
        return True
    
    # Create a mapping of node IDs
    node_ids = {node.id for node in nodes}
    
    # Build adjacency list and in-degree count
    graph = defaultdict(list)
    in_degree = defaultdict(int)
    
    # Initialize in-degree for all nodes
    for node in nodes:
        in_degree[node.id] = 0
    
    # Build the graph from edges
    for edge in edges:
        source = edge.source
        target = edge.target
        
        # Only process edges where both source and target nodes exist
        if source in node_ids and target in node_ids:
            graph[source].append(target)
            in_degree[target] += 1
    
    # Find all nodes with no incoming edges (sources)
    queue = deque([node_id for node_id in node_ids if in_degree[node_id] == 0])
    processed_count = 0
    
    # Process nodes in topological order
    while queue:
        current = queue.popleft()
        processed_count += 1
        
        # Remove current node and decrease in-degree of its neighbors
        for neighbor in graph[current]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    # If we processed all nodes, there's no cycle (it's a DAG)
    # If we couldn't process all nodes, there's a cycle (not a DAG)
    return processed_count == len(node_ids)

@app.post('/pipelines/parse')
def parse_pipeline(pipeline: PipelineRequest):
    """
    Parse the pipeline and return the number of nodes, edges, and whether it's a DAG.
    """
    nodes = pipeline.nodes
    edges = pipeline.edges
    
    num_nodes = len(nodes)
    num_edges = len(edges)
    is_dag_result = is_dag(nodes, edges)
    
    return {
        'num_nodes': num_nodes,
        'num_edges': num_edges,
        'is_dag': is_dag_result
    }
