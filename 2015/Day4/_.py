import hashlib


secret_key = "iwrupvqb"
number = 1

while True:
    text = secret_key + str(number)
    hash_object = hashlib.md5(text.encode())
    md5_hash = hash_object.hexdigest()
    
    ## Quest 1 war 00000 Quest 2 war 000000
        
    if md5_hash.startswith("000000"):
        print("Kleinste Zahl:", number)
        print("Hash:", md5_hash)
        break
    
    number += 1
