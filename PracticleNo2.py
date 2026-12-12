#Model Based Reflex Agent
# 0--Free cell ,1--obstacle
grid = [
    [0,0,0],
    [1,1,0],
    [0,0,0]
]

#Define Starting position of Agent
agent = [0,0]

#Define the goal position
goal = [2,2]

#Create a internal state to remember previous visited  cell
internal_state = []

#Display the starting position
print("Agent start at :",agent)

while agent!=goal :
    #store the current position of internal state
    internal_state.append(agent.copy())         #Why copy()? It stores a separate copy of the position so that future changes to agent do not change the stored position.

    row = agent[0]
    col = agent[1]

    #Try to move Right
    if col+1<3 and grid[row][col+1] == 0:
        agent[1] = agent[1] + 1

    #if right is block Try, to move down
    elif row+1<3 and grid[row+1][col] == 0:
        agent[0] = agent[0] + 1
    
    #if both right and down is blocked
    else:
        print("Agent is blocked !")
        break

    #Display new position
    print("agent move to ",agent)

if agent == goal:
    print("Goal reached!")

#Display agent's internal memory
print("Internal State",internal_state)



