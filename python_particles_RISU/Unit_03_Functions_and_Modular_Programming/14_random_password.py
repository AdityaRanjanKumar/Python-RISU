import random
import string

def gen_password(length=8):
    chars = string.ascii_letters + string.digits
    pwd = ""
    for i in range(length):
        pwd += random.choice(chars)
    return pwd

if __name__ == "__main__":
    print("Password:", gen_password(10))
