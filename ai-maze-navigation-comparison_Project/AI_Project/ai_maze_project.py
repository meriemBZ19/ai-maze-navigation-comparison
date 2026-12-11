
"""
5COM2003 Artificial Intelligence Project
Maze Navigation using:
1. Finite State Machine (FSM)
2. Behaviour Tree (BT)
3. Utility-Based System (UBS)

"""

import random
import time
from statistics import mean

# Maze layout:
# 0 = navigable path
# 1 = obstacle/wall
MAZE = [
    [0,0,0,1,0,0,0],
    [1,1,0,1,0,1,0],
    [0,0,0,0,0,1,0],
    [0,1,1,1,0,0,0],
    [0,0,0,1,0,1,0],
    [0,1,0,0,0,1,0],
    [0,0,0,1,0,0,0]
]
# Starting position of the agent
START=(0,0)

# Goal position that the agent must reach
GOAL=(6,6)

# Shortest possible path in this maze
OPTIMAL_PATH=12

# Available movement directions:
# Down, Up, Right, Left
MOVES=[(1,0),(-1,0),(0,1),(0,-1)]

# Calculates Manhattan distance between two positions.
# Used as a heuristic to estimate distance to the goal.
def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

# Environment class responsible for validating positions
# and providing neighbouring cells within the maze.
class MazeEnvironment:
    def __init__(self):
        self.grid=MAZE

    # Checks whether a position is inside the maze
    # and not blocked by an obstacle.
    def valid(self,pos):
        r,c=pos
        return (
            0<=r<len(self.grid)
            and 0<=c<len(self.grid[0])
            and self.grid[r][c]==0
        )
    
    # Returns all valid neighbouring positions
    # that the agent can move to.
    def neighbors(self,pos):
        result=[]
        for dr,dc in MOVES:
            n=(pos[0]+dr,pos[1]+dc)
            if self.valid(n):
                result.append(n)
        return result

# Base class shared by all agent architectures.
# Stores movement statistics and visited locations.
class AgentBase:

    def __init__(self, env):

        self.env = env

        self.position = START

        self.steps = 0

        # Counts collisions with walls
        self.collisions = 0

        # Counts invalid movement attempts
        self.invalid_attempts = 0

        self.visited = set()
    
    # Moves the agent to a valid position
    # and updates movement statistics.
    def move(self, new_pos):

        self.position = new_pos

        self.steps += 1

        self.visited.add(new_pos)
    
    # Attempts a movement and records collisions
    # if the destination is invalid.
    def attempt_move(self, pos):

        if self.env.valid(pos):

            self.move(pos)

        else:

            self.collisions += 1

            self.invalid_attempts += 1

# Finite State Machine controller.
# Behaviour changes according to predefined states.
class FSMAgent(AgentBase):

    EXPLORING = "Exploring"
    AVOIDING = "AvoidingObstacle"
    PATH_CORRECTION = "PathCorrection"
    REACHING = "ReachingGoal"

    def __init__(self, env):
        super().__init__(env)
        self.state = self.EXPLORING

    def choose_action(self):

        neighbors = self.env.neighbors(self.position)

        if not neighbors:
            return self.position

        distance = manhattan(self.position, GOAL)

        if distance <= 2:
            self.state = self.REACHING

        elif len(neighbors) <= 1:
            self.state = self.AVOIDING

        elif self.position in self.visited:
            self.state = self.PATH_CORRECTION

        else:
            self.state = self.EXPLORING

        if self.state == self.REACHING:

            return min(
                neighbors,
                key=lambda n: manhattan(n, GOAL)
            )

        elif self.state == self.AVOIDING:

            return random.choice(neighbors)

        elif self.state == self.PATH_CORRECTION:

            unvisited = [
                n for n in neighbors
                if n not in self.visited
            ]

            if unvisited:
                return random.choice(unvisited)

            return random.choice(neighbors)

        return min(
            neighbors,
            key=lambda n: manhattan(n, GOAL)
        )

# Base node class for Behaviour Tree implementation.
class Node:
    def run(self,agent):
        raise NotImplementedError

# Condition node evaluates a logical expression.
class Condition(Node):
    def __init__(self,func):
        self.func=func

    def run(self,agent):
        return self.func(agent)

# Action node performs an action when executed.
class Action(Node):
    def __init__(self,func):
        self.func=func

    def run(self,agent):
        self.func(agent)
        return True

# Sequence node executes children in order.
# Fails if any child fails.
class Sequence(Node):
    def __init__(self,*children):
        self.children=children

    def run(self,agent):
        for child in self.children:
            if not child.run(agent):
                return False
        return True

# Selector node executes children until one succeeds.
class Selector(Node):
    def __init__(self,*children):
        self.children=children

    def run(self,agent):
        for child in self.children:
            if child.run(agent):
                return True
        return False

# Behaviour Tree controller using Selector,
# Sequence, Condition, and Action nodes.
class BehaviourTreeAgent(AgentBase):

    def __init__(self, env):

        super().__init__(env)

        self.next_move = self.position
        
        # Behaviour Tree structure:
        # 1. Reach goal if nearby
        # 2. Handle obstacle situations
        # 3. Otherwise move toward goal
        self.tree = Selector(

            Sequence(

                Condition(
                    lambda a:
                    manhattan(a.position, GOAL) <= 2
                ),

                Action(
                    lambda a:
                    setattr(
                        a,
                        "next_move",
                        min(
                            a.env.neighbors(a.position),
                            key=lambda n:
                            manhattan(n, GOAL)
                        )
                    )
                )
            ),

            Sequence(

                Condition(
                    lambda a:
                    len(a.env.neighbors(a.position)) <= 1
                ),

                Action(
                    lambda a:
                    setattr(
                        a,
                        "next_move",
                        random.choice(
                            a.env.neighbors(a.position)
                        )
                    )
                )
            ),

            Action(
                lambda a:
                setattr(
                    a,
                    "next_move",
                    min(
                        a.env.neighbors(a.position),
                        key=lambda n:
                        manhattan(n, GOAL)
                    )
                )
            )
        )
    # Executes the Behaviour Tree and returns
    # the selected movement.
    def choose_action(self):

        self.tree.run(self)

        return self.next_move

# Utility-Based System controller.
# Chooses actions with the highest utility value.
class UtilityAgent(AgentBase):

    # Weight values used in utility calculation.
    GOAL_WEIGHT = 0.5
    OBSTACLE_WEIGHT = 0.3
    PATH_WEIGHT = 0.2
    # Evaluates obstacle density around a position.
    def obstacle_score(self, pos):

        score = 0

        for dr, dc in MOVES:

            test = (
                pos[0] + dr,
                pos[1] + dc
            )

            if not self.env.valid(test):
                score += 1

        return score
    # Rewards unexplored positions and penalises revisits.
    def path_efficiency(self, pos):

        if pos in self.visited:
            return -3

        return 2
    # Calculates overall utility score for a position.
    def utility(self, pos):

        goal_component = (
            -manhattan(pos, GOAL)
            * self.GOAL_WEIGHT
        )

        obstacle_component = (
            self.obstacle_score(pos)
            * self.OBSTACLE_WEIGHT
        )

        path_component = (
            self.path_efficiency(pos)
            * self.PATH_WEIGHT
        )

        return (
            goal_component
            + obstacle_component
            + path_component
        )
    # Selects the neighbouring position
    # with the highest utility score.
    def choose_action(self):

        neighbors = self.env.neighbors(
            self.position
        )

        return max(
            neighbors,
            key=self.utility
        )

# Executes one simulation run and
# collects performance metrics.
def run_single(agent_class,max_steps=100):

    env=MazeEnvironment()

    agent=agent_class(env)

    start_time=time.perf_counter()
    
    # Continue simulation until the goal is reached
    # or maximum step limit is exceeded.
    while agent.position != GOAL and agent.steps < max_steps:

        nxt = agent.choose_action()

        agent.attempt_move(nxt)

    elapsed=time.perf_counter()-start_time

    success=(agent.position==GOAL)

    # Calculate path efficiency
    path_efficiency = (
        OPTIMAL_PATH /
        max(agent.steps, OPTIMAL_PATH)
    )

    return {

        "success": success,

        "steps": agent.steps,

        "time": elapsed,

        "avoidance":
            1 - (
                agent.collisions /
                max(agent.steps,1)
            ),

        "path_efficiency":
            path_efficiency
    }

# Executes multiple simulation runs and
# computes average performance statistics.
def evaluate(agent_class,runs=1000):
    # Run the specified number of simulations.
    results = [
        run_single(agent_class)
        for _ in range(runs)
    ]

    success_rate = (
        sum(
            r["success"]
            for r in results
        ) / runs
    ) * 100

    avg_steps = mean(
        r["steps"]
        for r in results
    )

    avg_time = mean(
        r["time"]
        for r in results
    )

    avg_avoidance = mean(
        r["avoidance"]
        for r in results
    )

    avg_efficiency = mean(
        r["path_efficiency"]
        for r in results
    )

    return {

        "success_rate":
            round(success_rate,2),

        "avg_steps":
            round(avg_steps,2),

        "avg_time":
            round(avg_time,6),

        "avoidance_rate":
            round(avg_avoidance*100,2),

        "path_efficiency":
            round(avg_efficiency*100,2)
    }

# Displays performance results in table format.
def print_table(data):

    print("\nPERFORMANCE RESULTS")

    print("-"*100)

    print(
        f"{'Architecture':<20}"
        f"{'Success %':<15}"
        f"{'Steps':<15}"
        f"{'Efficiency %':<15}"
        f"{'Avoidance %':<15}"
        f"{'Time'}"
    )

    print("-"*100)

    for name,metrics in data.items():

        print(

            f"{name:<20}"

            f"{metrics['success_rate']:<15}"

            f"{metrics['avg_steps']:<15}"

            f"{metrics['path_efficiency']:<15}"

            f"{metrics['avoidance_rate']:<15}"

            f"{metrics['avg_time']}"
        )

# Main program execution.
# Evaluates all AI architectures and prints results.
if __name__=="__main__":
    print("Running 1000 simulations per architecture...\n")

    results={
        "FSM":evaluate(FSMAgent,1000),
        "Behaviour Tree":evaluate(BehaviourTreeAgent,1000),
        "Utility System":evaluate(UtilityAgent,1000)
    }

    print_table(results)

    print("\nSuggested report metrics:")
    print(results)                                          