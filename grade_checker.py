def check_grade(score):
    if score <0 or score > 100:
        raise ValueError("Score must be between 0 and 100.")
    if score >=70:
        return "Passing"
    else:
        return "Not passing"