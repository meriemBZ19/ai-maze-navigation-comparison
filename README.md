# AI Maze Navigation: Comparison of Three Decision-Making Architectures

## Project Overview

This project explores and compares three Artificial Intelligence (AI) decision-making architectures through a maze navigation simulation developed using Python.

The project investigates how different AI architectures make decisions, navigate obstacles, and reach a destination within a grid-based maze environment.

The three architectures implemented are:

1. **Finite State Machine (FSM):** Uses predefined states to control the agent's behaviour.
2. **Behaviour Tree (BT):** Uses a hierarchical structure of conditions and actions to determine the agent's next movement.
3. **Utility-Based System (UBS):** Evaluates possible movements using utility scores and selects the option with the highest score.

Each architecture is tested under the same maze conditions to compare its navigation performance.

## Project Objectives

- Design and implement a Finite State Machine controller.
- Develop a Behaviour Tree controller.
- Create a Utility-Based decision-making system.
- Simulate maze navigation within a grid environment.
- Compare the performance of the three AI architectures.
- Analyse decision-making efficiency using quantitative metrics.

## Technologies Used

- **Programming Language:** Python 3
- **Libraries:**
  - `random` – Generates random movement decisions.
  - `time` – Measures simulation execution time.
  - `statistics` – Calculates average performance results.

## Maze Environment

The project uses a 7 × 7 grid-based maze.

- `0` represents a navigable path.
- `1` represents an obstacle or wall.
- Starting position: `(0, 0)`
- Goal position: `(6, 6)`

Each AI agent attempts to navigate from the starting position to the goal while avoiding obstacles.

## System Architecture

### 1. Finite State Machine (FSM)

The FSM agent changes its behaviour according to predefined states:

- Exploring
- Avoiding Obstacle
- Path Correction
- Reaching Goal

### 2. Behaviour Tree (BT)

The Behaviour Tree uses different nodes to control agent decisions:

- Condition Nodes
- Action Nodes
- Sequence Nodes
- Selector Nodes

The agent evaluates conditions and executes the appropriate movement action.

### 3. Utility-Based System (UBS)

The Utility-Based agent evaluates possible movements using three weighted factors:

- Goal distance
- Obstacle conditions
- Path efficiency

The agent selects the neighbouring position with the highest utility score.

## Performance Evaluation

Each architecture is evaluated through 1,000 simulation runs.

The following performance metrics are collected:

| Metric | Description |
|---|---|
| Success Rate | Percentage of simulations where the agent reaches the goal. |
| Average Steps | Average number of movements taken. |
| Average Execution Time | Average time required to complete a simulation. |
| Obstacle Avoidance Rate | Measures the agent's ability to avoid invalid movements. |
| Path Efficiency | Compares the agent's movements with the optimal path length. |

## How to Run the Project

### Requirements

- Python 3.x
- A code editor such as Visual Studio Code (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ai-maze-navigation-comparison.git
```

### Step 2: Open the Project Folder

```bash
cd ai-maze-navigation-comparison
```

### Step 3: Run the Python Program

```bash
python ai_maze_project.py
```

### Step 4: View the Results

The program runs 1,000 simulations for each architecture and displays a performance comparison table in the terminal.

## Project Files

```text
ai-maze-navigation-comparison/
│
├── ai_maze_project.py
├── README.md
└── project-report.pdf
```

## Learning Outcomes

Through this project, I explored:

- Artificial Intelligence decision-making techniques.
- Object-oriented programming in Python.
- Finite State Machines and Behaviour Trees.
- Utility-based decision-making.
- Maze navigation and obstacle avoidance.
- Simulation testing and performance evaluation.
- Comparing AI architectures using quantitative metrics.

## Author

**Meriem Boudebza**

BSc Computer Science (AI), SEGi University / University of Hertfordshire

Bachelor of Computer Science – Artificial Intelligence

## Academic Project

Module: 5COM2003 – Artificial Intelligence

**Note:** This project was developed for academic purposes as part of my Artificial Intelligence studies.
