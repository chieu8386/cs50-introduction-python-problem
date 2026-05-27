## Cách 1 Dùng thư viên Validator để kiểm tra email format

## Cách 2 dùng REGEX, tham khảo bên dưới
from validator_collection import validators, errors

def main():
    email_input = input("What's your email address? ").strip()
    print(validate(email_input))
    
def validate(email):
    try:
        validators.email(email)
        return f"Valid"
    except (errors.InvalidEmailError, errors.EmptyValueError):
        return f"Invalid"

if __name__ == "__main__":
    main()

'''
email_address = validators.email('test@domain.dev')
# The value of email_address will now be "test@domain.dev"

email_address = validators.email('this-is-an-invalid-email')
# Will raise a ValueError

try:
    email_address = validators.email(None)
    # Will raise an EmptyValueError
except errors.EmptyValueError:
    # Handling logic goes here
except errors.InvalidEmailError:
    # More handlign logic goes here

email_address = validators.email(None, allow_empty = True)
# The value of email_address will now be None

email_address = validators.email('', allow_empty = True)
# The value of email_address will now be None

is_email_address = checkers.is_email('test@domain.dev')
# The value of is_email_address will now be True

is_email_address = checkers.is_email('this-is-an-invalid-email')
# The value of is_email_address will now be False

is_email_address = checkers.is_email(None)
# The value of is_email_address will now be False
'''
## Cách 2 dùng REGEX để kiểm tra
'''
impor re

def main():
    email_input = input("What's your email address? ").strip()
    print(validate(email_input))
    
def validate(email):
    pattern = r"^[a-zA-Z0-9.!#$%&'*+\/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$"
    
    if re.fullmatch(pattern, email): # re.fullmatch để kiểm tra từ đầu tới cuối chuỗi
        return "Valid"
    else:
        return "Invalid"
    
if __name__ == "__main__":
    main()
'''