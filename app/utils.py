import bcrypt

def hash_password(password: str):
    # Password ko bytes mein badalna padta hai bcrypt ke liye
    pwd_bytes = password.encode('utf-8')
    # Salt generate karo
    salt = bcrypt.gensalt()
    # Hash karo
    hashed_password = bcrypt.hashpw(pwd_bytes, salt)
    # Wapis string mein badal kar return karo
    return hashed_password.decode('utf-8')

def verify_password(plain_password, hashed_password):
    # Dono ko bytes mein badal kar compare karo
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )