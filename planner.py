def generate_plan(topic, hours, level):
    hours = int(hours)
    level = int(level)

    plan = []

    # Strategy logic
    if level <= 3:
        strategy = "Focus only on core concepts and high-yield topics."
    elif level <= 6:
        strategy = "Revise important concepts and practice key questions."
    else:
        strategy = "Quick revision and focus on weak areas."

    # Hour allocation logic
    for i in range(1, hours + 1):
        if i <= int(hours * 0.6):
            task = f"Study important concepts of {topic}"
        elif i <= int(hours * 0.9):
            task = f"Practice questions on {topic}"
        else:
            task = "Quick revision + light rest"

        plan.append(f"Hour {i}: {task}")

    priority = f"Focus on core topics of {topic}, previous year questions, and high-weight concepts."
    skip = "Avoid deep theory, low-weight topics, and perfectionism."

    return {
        "strategy": strategy,
        "plan": plan,
        "priority": priority,
        "skip": skip
    }