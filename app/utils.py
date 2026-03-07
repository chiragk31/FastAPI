from passlib.context import CryptContext

pwd_context=CryptContext(schemes=['bcrypt'],deprecated='auto')


def hashPass(password):
    return pwd_context.hash(password)


def verify_user(plain_password,hash_password):
    return pwd_context.verify(plain_password,hash_password)