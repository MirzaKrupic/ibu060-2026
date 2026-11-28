from gradebook import scores


def grade_line(name, a, b, c):
    return name + ": average " + str(round(scores.average(a, b, c), 1)) + ", best " + str(scores.best(a, b, c))
