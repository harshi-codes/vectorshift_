# Pipeline Builder - Backend Integration

This project consists of a React frontend for building pipelines and a FastAPI backend for pipeline analysis.

## Backend Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Backend

Start the FastAPI server:
```bash
uvicorn main:app --reload --port 8000
```

The backend will be available at `http://localhost:8000`

### API Endpoints

#### POST /pipelines/parse
Analyzes a pipeline and returns the number of nodes, edges, and whether it forms a DAG.

**Request Body:**
```json
{
  "nodes": [
    {
      "id": "node-1",
      "type": "input",
      "position": {"x": 0, "y": 0},
      "data": {}
    }
  ],
  "edges": [
    {
      "source": "node-1",
      "target": "node-2"
    }
  ]
}
```

**Response:**
```json
{
  "num_nodes": 2,
  "num_edges": 1,
  "is_dag": true
}
```

## Frontend Setup

### Prerequisites
- Node.js 16 or higher
- npm or yarn

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

### Running the Frontend

Start the development server:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

### Configuration

The frontend is configured to connect to the backend at `http://localhost:8000` by default. You can override this by setting the `REACT_APP_API_URL` environment variable:

```bash
REACT_APP_API_URL=http://localhost:8000 npm start
```

## Usage

1. Start the backend server (see Backend Setup)
2. Start the frontend server (see Frontend Setup)
3. Open `http://localhost:3000` in your browser
4. Drag nodes onto the canvas to build your pipeline
5. Connect nodes by dragging from output handles to input handles
6. Click "Run Pipeline" to analyze the pipeline
7. An alert will display:
   - Number of nodes
   - Number of edges
   - Whether the pipeline is a DAG (Directed Acyclic Graph)

## DAG Detection

The backend uses a topological sort algorithm to detect cycles in the pipeline. A pipeline is considered a DAG if:
- It has no cycles (no circular dependencies)
- All nodes can be processed in a valid topological order

Pipelines with cycles are invalid and will return `is_dag: false`.

