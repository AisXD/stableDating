# proposers = {
#     "ais": ["ili", "p", "l", "o", "m", "n"],
#     "wah": ["n", "l", "o", "p", "m", "ili"],
#     "rin": ["m", "o", "ili", "p", "n", "l"],
#     "axe": ["ili", "n", "p", "m", "l", "o"],
#     "sim": ["m", "o", "n", "l", "p", "ili"]
# }
# receivers = {
#     "ili": ["ais", "rin", "sim", "axe", "wah"],
#     "l": ["axe", "wah", "sim", "ais", "rin"],
#     "m": ["wah", "sim", "axe", "rin", "ais"],
#     "n": ["rin", "wah", "axe", "sim", "ais"],
#     "o": ["sim", "rin", "ais", "axe", "wah"],
#     "p": ["ais", "axe", "sim", "rin", "wah"]
# }
#testing what causes it to fail
proposers = {
    "ais": ["ili", "n"],
    "wah": ["n", "ili"],
    "rin": ["n", "ili"]
}
receivers = {
    "ili": ["ais", "wah", "rin"],
    "n": ["wah", "rin", "ais"]
}

#saves pairings
matches = {}

#goes through people on proposer's list in order 
options = {p: 0 for p in proposers}

#copies proposers list & keeps track of proposers who aren't matched
freeProposers = list(proposers.keys())

#while there are still free proposers, find a match for them 
while freeProposers:

    #p = first person on list of proposers
    #then it removes that person from list
    p = freeProposers.pop(0)

    #makes sure that the index of the options 
    #does not surpass the max index of the proposer's list
    if options[p] < len(proposers[p]):
        #r = next preferred receiver
        r = proposers[p][options[p]] 

        #move p's pointer forward for any future proposal
        options[p] += 1

        if r not in matches:
            matches[r] = p
        else:
            rm = matches[r] #receivers match
            pr = receivers[r] #receiver's preference list
            if pr.index(p) < pr.index(rm):
                matches[r] = p
                freeProposers.append(rm)
            else:
                freeProposers.append(p)

#Check stability
prMatch = {p:r for r, p in matches.items()} #proposer:receiver
stable = True

#checks every proposer and their preference list for blocking pairs
for p, pList in proposers.items():
    pcr = prMatch.get(p) #proposer's current match "p's current r"
    for r in pList:
        if r == pcr: #reached current match, stop checking lower ones
            break
        rcp = matches.get(r) #receiver's current match "r's current p"
        rList = receivers[r] #receiver's preference list
        #if receiver is free or prefers p over their current match, unstable
        if rcp is None or rList.index(p) < rList.index(rcp):
            stable = False

#check for singles & put into a list
confidentP = [p for p in proposers if p not in prMatch]
secureR = [r for r in receivers if r not in matches]
singlesPool = list(confidentP) + list(secureR)

print("Matches:", matches)
print("Stable?", stable)
print("Satisfied Singles:", singlesPool)
