
import string 
import random
al = string.digits+string.ascii_uppercase+string.ascii_lowercase
def generate_short_code(size = 5):
    return  ''.join(random.choices(al,k=size))
    
    

     