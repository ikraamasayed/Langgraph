from typing import TypedDict, Dict, List
from langgraph.graph import StateGraph , START , END
from IPython.display import display ,Image
import random
import logging as log

log.basicConfig(
    level=log.DEBUG,
    # format='%(asctime)s - %(levelname)s - %(message)s',
    # format='%(asctime)s %(name)s::%(module)s:%(lineno)d %(levelname)s - %(message)s',
    format='%(name)s::%(module)s:%(lineno)d %(levelname)s - %(message)s',
    # datefmt='%Y-%m-%d %H:%M:%S'
)


log.debug("import created !")

class AgentState(TypedDict):
    player_name:str
    target_number:int
    guesses:List[int]
    attempts:int
    hint:str
    lower_bound:int
    upper_bound:int
log.debug("Agent state class created !")


def setup(state:AgentState)->AgentState:
    state["player_name"] = f"Welcome, {state['player_name']}!"
    state["target_number"] = random.randint(1, 20)
    state["guesses"] = []
    state["attempts"] = 0
    state["hint"] = "Game started! Try to guess the number."
    state["lower_bound"] = 1 
    state["upper_bound"] = 20 
    log.debug(f"{state['player_name']} The game has begun. I'm thinking of a number between 1 and 20.")
    return state
log.debug("setup function created!")


def guess_node(state:AgentState)->AgentState:
    present_guess = random.randint(1,20)
    state['attempts']+=1
    log.debug(f"attempts updated {state['attempts']}")
    return state
log.debug("guess node created !")



t1 = AgentState(player_name="Ikrama")
T=setup(t1)
log.debug(T)
log.debug(guess_node(T))


