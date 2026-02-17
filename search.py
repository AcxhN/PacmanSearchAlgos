# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util
from game import Directions
from typing import List

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()




def tinyMazeSearch(problem: SearchProblem) -> List[Directions]:
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    "*** YOUR CODE HERE ***"
    fringe = util.Stack() # using stack from util.py for autograder
    fringe.push((problem.getStartState(), []))
    visited = set() # use set instead of list for O(1) lookup instead of O(n), check autograder requirements

    while not fringe.isEmpty():
        currentState, path = fringe.pop()

        if currentState in visited:
            continue  # skip already visited states

        if problem.isGoalState(currentState):  # goal test
            return path  # return the sequence of actions

        visited.add(currentState)  # mark node as visited (changed from list.append() to set.add())

        # expand node and push successors onto the stack
        for successor, action, _ in problem.getSuccessors(currentState): # _ should be cost, but dfs does not use cost only ucs and A* search do
            fringe.push((successor, path + [action]))  # append action to path

    return list()  # return empty list if no solution is found
    # util.raiseNotDefined()
    # REMARKS:
    # this dfs implementation is complete because there's an if checking for cycles in the graph
    # dfs is not optimal, it finds the "leftmost" soln regardless of depth or cost


def breadthFirstSearch(problem: SearchProblem) -> List[Directions]:
    """Search the shallowest nodes in the search tree first."""
    "*** YOUR CODE HERE ***"
        # BFS means fringe is a FIFO queue
    # initialization
    fringe = util.Queue()  # using queue (FIFO) for BFS
    fringe.push((problem.getStartState(), []))
    visited = set()  

    while not fringe.isEmpty():
        currentState, path = fringe.pop()

        if currentState in visited:
            continue  

        if problem.isGoalState(currentState):  
            return path  

        visited.add(currentState)  

        for successor, action, _ in problem.getSuccessors(currentState):  # _ should be cost, but BFS does not use cost only UCS and A* search do
            fringe.push((successor, path + [action]))  

    return list();  
    # util.raiseNotDefined()
    # REMARKS:
    # logic is the same as dfs except the fringe is a queue instead of a stack 
    # this BFS implementation is complete
    # BFS is optimal in an unweighted graph, meaning it finds the shortest path in terms of steps

def uniformCostSearch(problem: SearchProblem) -> List[Directions]:
    """Search the node of least total cost first."""
    "*** YOUR CODE HERE ***"
    # fringe is priority queue for UCS where priority = total cost
    fringe = util.PriorityQueue()
    fringe.push((problem.getStartState(), [], 0), 0)  # recall it's a tuple: (state, path, total cost)
    visited = list()  

    while not fringe.isEmpty():
        currentState, path, totalCost = fringe.pop()  # pop the lowest-cost node

        if currentState in visited:
            continue  

        if problem.isGoalState(currentState):  
            return path 

        visited.append(currentState)  

        for successor, action, cost in problem.getSuccessors(currentState):
            newCost = totalCost + cost  
            fringe.push((successor, path + [action], newCost), newCost)  # push with priority

    return list()  
    #util.raiseNotDefined()
    # REMARKS:
    # make sure to track total path
    # UCS is essentially bfs, so it's complete
    # ucs is also optimal 

def nullHeuristic(state, problem=None) -> float:
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic) -> List[Directions]:
    """Search the node that has the lowest combined cost and heuristic first."""
    "*** YOUR CODE HERE ***"
    # Fringe for astar is PQ where priority = cost + heuristic
    fringe = util.PriorityQueue()
    startState = problem.getStartState()
    fringe.push((startState, [], 0), heuristic(startState, problem))  # (state, path, total cost)
    
    visited = dict()  # dictionary is best to track best known cost for each state

    while not fringe.isEmpty():
        currentState, path, totalCost = fringe.pop()  # pop the lowest-cost node

        # if the state has been visited with a lower cost, skip it
        if currentState in visited and visited[currentState] <= totalCost:
            continue  

        if problem.isGoalState(currentState):
            return path  

        # mark state as visited with its total cost
        visited[currentState] = totalCost  

        for successor, action, cost in problem.getSuccessors(currentState):
            newCost = totalCost + cost  
            priority = newCost + heuristic(successor, problem)  # A* priority: g(n) + h(n)
            fringe.push((successor, path + [action], newCost), priority)  

    return list()  
    #util.raiseNotDefined()

# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
