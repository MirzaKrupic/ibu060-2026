votes = {}

for i in range(5):
    subject = input("Vote: ")
    votes[subject] = votes.get(subject, 0) + 1

for subject in votes:
    print(subject, votes[subject])
