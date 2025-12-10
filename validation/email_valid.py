import re

def email_validator(email):

    return re.match(r'^[a-zA-Z][a-zA-Z0-9.#$%&*!]{3,}\@(gmail|hotmail|yahoo|zoho)\.(com|in|us|uk)',email)
