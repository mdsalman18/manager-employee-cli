import bcrypt

def password_hash(password):
    return bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt())

def check_password(normal_pw,hash_pw):
    #checkpw
    return bcrypt.checkpw(normal_pw.encode('utf-8'),hash_pw.encode('utf-8'))