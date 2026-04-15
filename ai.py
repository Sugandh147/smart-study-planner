def get_ai_suggestions(total, completed, days_left):
    suggestions = []

    if total == 0:
        return ["Start by creating a study plan."]

    progress = completed / total

    if progress < 0.3:
        suggestions.append("⚠️ You are falling behind. Increase daily study time.")

    if progress > 0.7:
        suggestions.append("🔥 Great progress! Keep it consistent.")

    if days_left > 0:
        remaining = total - completed
        needed_per_day = remaining / days_left

        suggestions.append(f"📊 You need ~{int(needed_per_day)} lectures/day to finish on time.")

    return suggestions