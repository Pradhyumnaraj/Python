def total_scores(students):
    totals = []
    for marks in students:
        total = 0
        for mark in marks:
            total += mark
        totals.append(total)
    return totals
