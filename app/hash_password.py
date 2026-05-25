import bcrypt 



def hash_password(password:str):
    # encode the password in bytes for hashing in
    bytes = password.encode("utf-8")
    # generate random salt this makes similar passwords look unidentical
    salt = bcrypt.gensalt()
    
    hashed_pass = bcrypt.hashpw(bytes,salt=salt).decode("utf-8")
    return hashed_pass

def match_pass(password:str,hashed_password:str):
   
    return(bcrypt.checkpw(password=password.encode("utf-8"),hashed_password=hashed_password.encode("utf-8")))

