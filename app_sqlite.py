from ortools.sat.python import cp_model

# Sample Data
teachers = ["T1", "T2", "T3"]
subjects = ["Math", "Physics", "Chemistry"]
rooms = ["R1", "R2"]
days = ["Mon", "Tue"]
slots = ["9-10", "10-11"]

# Create Model
model = cp_model.CpModel()

# Decision variables: timetable[day][slot][room] = subject-teacher
timetable = {}
for d in days:
    for s in slots:
        for r in rooms:
            for sub in subjects:
                for t in teachers:
                    timetable[(d, s, r, sub, t)] = model.NewBoolVar(f"{d}{s}{r}{sub}{t}")

# Constraints

# 1. One subject-teacher per room per timeslot
for d in days:
    for s in slots:
        for r in rooms:
            model.Add(sum(timetable[(d, s, r, sub, t)] 
                          for sub in subjects for t in teachers) <= 1)

# 2. Teacher cannot be in two rooms at the same time
for d in days:
    for s in slots:
        for t in teachers:
            model.Add(sum(timetable[(d, s, r, sub, t)] 
                          for sub in subjects for r in rooms) <= 1)

# 3. Each subject should be assigned at least once
for sub in subjects:
    model.Add(sum(timetable[(d, s, r, sub, t)]
                  for d in days for s in slots for r in rooms for t in teachers) >= 1)

# Solve
solver = cp_model.CpSolver()
status = solver.Solve(model)

# Output
if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print("\nGenerated Timetable:\n")
    for d in days:
        for s in slots:
            for r in rooms:
                for sub in subjects:
                    for t in teachers:
                        if solver.Value(timetable[(d, s, r, sub, t)]):
                            print(f"{d} {s} | Room {r}: {sub} by {t}")
else:
    print("No feasible timetable found.")