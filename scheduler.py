from datetime import datetime

def generate_plan(subjects, exam_date, hours_per_day):
    today = datetime.today()
    exam = datetime.strptime(exam_date, "%Y-%m-%d")
    days_left = (exam - today).days

    if days_left <= 0:
        return []

    # 1 lecture = 30 mins
    lectures_per_day = int(hours_per_day * 2)

    # Remove invalid subjects
    subjects = [s for s in subjects if s["name"] and s["lectures"] > 0]

    if not subjects:
        return []

    plan = []

    for day in range(days_left):
        daily_plan = []
        remaining_capacity = lectures_per_day

        # 🔥 SORT by remaining lectures (BIGGEST FIRST)
        subjects.sort(key=lambda x: x["lectures"], reverse=True)

        for sub in subjects:
            if sub["lectures"] <= 0 or remaining_capacity <= 0:
                continue

            # 🔥 TAKE AS MANY AS POSSIBLE (NOT JUST 1)
            lectures_today = min(sub["lectures"], remaining_capacity)

            sub["lectures"] -= lectures_today
            remaining_capacity -= lectures_today

            daily_plan.append({
                "subject": sub["name"],
                "lectures": lectures_today
            })

        if daily_plan:
            plan.append({
                "day": f"Day {day+1}",
                "tasks": daily_plan
            })

    return plan