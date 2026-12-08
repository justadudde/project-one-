import math

fps = []
speed = []
reaction_time = []
breaking_distance = []
road = {'dry': 22, 'wet':15, 'icy': 5, }


# MATH 1 

# MPH CONVERTION TO FPS
print('SPEED IN MPH?')
number = int(input('>'))

fps = number * 1.467
fps = math.trunc (fps * 100)/100

# REACTION TIME 
print('REACTION TIME?')
time = float(input('>'))
reaction_time = fps * time


# ROAD CONDITION
while True:
     print('Road Condition (Dry, Wet, Icy)?')
     user = input('>')
     
     if user == 'dry' or user == 'wet' or user == 'icy':
         reaction_distance = fps ** 2 / (2 * reaction_time) 
         reaction_distance = math.trunc(reaction_distance*100)/100
         print(reaction_distance)
         break
     else:
         print('try again?')


print('OBJECT DISTANCE IN FT?')
obdistance = int(input('?'))


stoping_distance = (int(reaction_distance) + int(breaking_distance))

print = (stoping_distance)

 

