#Rules:
#Marks should be between 0-100
#Negative marks are Invalid
#Marks greater than 100 are invalid

#1.Create ur own class of exception.
#2.Inherit Parent Class-Exception\

#pass :used for creating empty '{}'

class InvalidMarkError(Exception):
    pass
def validate_marks(marks):
    if marks<0 or marks>100:
        raise InvalidMarkError("Marks should be between 0-100")
    print("Valid Marks")

validate_marks(-20)
validate_marks(100)
validate_marks(101)


def validate_marks(marks):
    if marks<0 or marks>100:
        raise InvalidMarkError("Marks should be between 0-100")
    print("Valid Marks")
try:
    validate_marks(-20) 
except InvalidMarkError as e:
    print(e)