
#import the whole module at one goo
import math

math.sqrt(16)

# import the perticular method from the module

from math import sqrt,pi

sqrt(161)


import random
random_number = random.randint(1000,9000)
ranom_choice = random.choice(['apple','banana','kiwi','orange'])
print(random_number,ranom_choice)


import datetime

today_date= datetime.date.today()
print(today_date)


import os
cwd = os.getcwd()
print (cwd)