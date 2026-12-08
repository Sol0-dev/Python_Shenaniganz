## Conditional statement if with function
def evaluate_age(age):
    if age >= 12: 
        message = "your Teen"
    elif age >= 10:
        message = "your Young"
    else:
        message = "your Old"

    return message

print(evaluate_age(0))
