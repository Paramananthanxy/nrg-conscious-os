"""
Neural Graph
Builds and maintains an associative semantic graph of conversation topics.
Detects patterns and strong associations over time.
"""

import json
import os
import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GRAPH_FILE = os.path.join(BASE_DIR, "graph.json")
TIMELINE_FILE = os.path.join(BASE_DIR, "neural_timeline.json")


def load_graph():
    """Load the semantic graph from storage."""
    if not os.path.exists(GRAPH_FILE):
        return {}
    
    try:
        with open(GRAPH_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except:
        return {}


def save_graph(graph):
    """Save the semantic graph to disk."""
    try:
        with open(GRAPH_FILE, "w", encoding="utf-8") as f:
            json.dump(graph, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ Graph save error: {e}")


# Load graph on startup
graph = load_graph()


def update_graph(nodes, description=""):
    """
    Update the graph with new node associations.
    Increments edge weights when nodes co-occur.
    
    Args:
        nodes (list): List of node names to associate
        description (str): Optional description of context
    """
    global graph
    
    # Ensure all nodes exist
    for node in nodes:
        if node not in graph:
            graph[node] = {}
    
    # Create/strengthen edges between nodes
    for node in nodes:
        for other in nodes:
            if node == other:
                continue
            
            if other not in graph[node]:
                graph[node][other] = 0
            
            graph[node][other] += 1
    
    save_graph(graph)
    
    # Record in timeline
    try:
        events = []
        if os.path.exists(TIMELINE_FILE):
            with open(TIMELINE_FILE, "r", encoding="utf-8") as f:
                try:
                    events = json.load(f)
                except:
                    pass
        
        if len(nodes) > 1:
            events.append({
                "timestamp": datetime.datetime.now().isoformat(),
                "nodes": nodes,
                "description": description
            })
            
            # Keep last 1000 events
            events = events[-1000:]
            
            with open(TIMELINE_FILE, "w", encoding="utf-8") as f:
                json.dump(events, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"⚠️ Timeline error: {e}")


def get_graph():
    """Return the current graph structure."""
    return graph


def get_strong_patterns(threshold=3):
    """
    Get strong associative patterns (edges with high weight).
    
    Args:
        threshold (int): Minimum edge weight to include
    
    Returns:
        list: [(node1, node2, weight), ...] sorted by weight
    """
    patterns = []
    
    for node, connections in graph.items():
        for other, weight in connections.items():
            if weight >= threshold:
                patterns.append((node, other, weight))
    
    # Sort by weight descending
    patterns.sort(key=lambda x: x[2], reverse=True)
    
    return patterns


def get_node_strength(node):
    """Get total connection strength for a node."""
    if node not in graph:
        return 0
    
    return sum(graph[node].values())


def get_related_nodes(node, limit=5):
    """Get the most strongly associated nodes."""
    if node not in graph:
        return []
    
    connections = graph[node]
    sorted_connections = sorted(
        connections.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return [n[0] for n in sorted_connections[:limit]]


def visualize_graph_structure():
    """Return graph in visualization-friendly format."""
    nodes = []
    edges = []
    
    # Create node list
    for node_name in graph.keys():
        nodes.append({
            "id": node_name,
            "label": node_name,
            "strength": get_node_strength(node_name)
        })
    
    # Create edge list
    seen = set()
    for node, connections in graph.items():
        for other, weight in connections.items():
            edge_key = tuple(sorted([node, other]))
            if edge_key not in seen:
                edges.append({
                    "from": node,
                    "to": other,
                    "weight": weight
                })
                seen.add(edge_key)
    
    return {
        "nodes": nodes,
        "edges": edges,
        "total_nodes": len(nodes),
        "total_edges": len(edges)
    }


def get_graph_timeline(limit=20):
    """Get recent pattern occurrences."""
    try:
        if os.path.exists(TIMELINE_FILE):
            with open(TIMELINE_FILE, "r", encoding="utf-8") as f:
                timeline = json.load(f)
                return timeline[-limit:]
    except:
        pass
    
    return []


def reset_graph():
    """Clear all graph data (use with caution)."""
    global graph
    graph = {}
    save_graph(graph)
    print("🔄 Neural graph reset.")
