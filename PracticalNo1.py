#Simple reflexive  agent -- Vacum cleaner
# Definition of Simple Reflexive Agent -- A simple reflex agent is the most basic type of artificial intelligence (AI) agent that selects actions based only on the current environmental input, ignoring past history or future consequences.

environment = {
    "A" : "Dirty",
    "B" : "Clean"
}

position = "A"

print("Initiall Environment",environment)
print("Vacum is at:",position)

if environment[position] == "Dirty":
    print("Action : Suck")
    environment[position] = "Clean"
else:
    print("Action : Move")



position = "B"
print("\n Vacume move to",position)

if environment[position] == "Dirty":
    print("Action : Suck")
    environment[position] = "clean"
else:
    print("Action : No action required")

print("\n Final Environment :",environment)





