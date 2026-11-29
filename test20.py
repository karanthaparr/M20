def analyze_scores():
    scores = {}
    
    # Input student scores
    while True:
        name = input("Enter student name (or 'done' to finish): ")
        if name.lower() == 'done':
            break
        try:
            score = float(input(f"Enter {name}'s score: "))
            scores[name] = score
        except ValueError:
            print("Invalid score. Please enter a number.")

    if not scores:
        print("No scores entered.")
        return

    # Calculate class average
    total_score = 0
    for score in scores.values():
        total_score += score
    class_average = total_score / len(scores)
    print(f"\nClass Average: {class_average:.2f}")

    # Find the top scorer
    top_scorer = ""
    highest_score = -1
    for name, score in scores.items():
        if score > highest_score:
            highest_score = score
            top_scorer = name
    print(f"Top Scorer: {top_scorer} with a score of {highest_score}")

    # Look up student scores
    while True:
        search_name = input("\nEnter a student's name to look up their score (or 'done' to finish): ")
        if search_name.lower() == 'done':
            break
        if search_name in scores:
            print(f"{search_name}'s score: {scores[search_name]}")
        else:
            print(f"{search_name} not found in the records.")

analyze_scores()