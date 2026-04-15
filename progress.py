def adjust_plan(plan, missed_day_index):
    missed_tasks = plan[missed_day_index]["tasks"]
    remaining_days = len(plan) - missed_day_index - 1

    if remaining_days <= 0:
        return plan

    for task in missed_tasks:
        distribute = max(1, task["lectures"] // remaining_days)

        for i in range(missed_day_index + 1, len(plan)):
            plan[i]["tasks"].append({
                "subject": task["subject"],
                "lectures": distribute
            })

    return plan