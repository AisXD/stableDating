proposers = {
    "ais": ["ili", "p", "l", "o", "m", "n"],
    "wah": ["n", "l", "o", "p", "m", "ili"],
    "rin": ["m", "o", "ili", "p", "n", "l"],
    "axe": ["ili", "n", "p", "m", "l", "o"],
    "sim": ["m", "o", "n", "l", "p", "ili"]
}
receivers = {
    "ili": ["ais", "rin", "sim", "axe", "wah"],
    "l": ["axe", "wah", "sim", "ais", "rin"],
    "m": ["wah", "sim", "axe", "rin", "ais"],
    "n": ["rin", "wah", "axe", "sim", "ais"],
    "o": ["sim", "rin", "ais", "axe", "wah"],
    "p": ["ais", "axe", "sim", "rin", "wah"]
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

   
