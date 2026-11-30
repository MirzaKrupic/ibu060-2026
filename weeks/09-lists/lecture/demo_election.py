names = []
votes = []
vote = input("Vote: ")
while vote != "end":
    if vote in names:
        i = names.index(vote)
        votes[i] = votes[i] + 1
    else:
        names.append(vote)
        votes.append(1)
    vote = input("Vote: ")

for i in range(len(names)):
    print(names[i], votes[i])
winner = names[votes.index(max(votes))]
print("Winner:", winner)
