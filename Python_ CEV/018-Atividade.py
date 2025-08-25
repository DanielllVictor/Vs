from math import sin, cos, tan, radians
ang = float ( input ("digite o ângulo que você deseja: "))
seno = sin(radians(ang))
coss = cos(radians(ang))
tang = tan(radians(ang))
print("O ângulo de {} tem o SENO de {:.2f}".format(ang, seno))
print("O ângulo de {} tem o COSSENO de {:.2f}".format(ang, coss))
print("O ângulo de {} tem a TANGENTE de {:.2f}".format(ang, tang))

#import math
#ang = float ( input ("digite o ângulo que você deseja: "))
#seno = math.sin(math.radians(ang))
#coss = math.cos(math.radians(ang))
#tang = math.tan(math.radians(ang))
#print("O ângulo de {} tem o SENO de {:.2f}".format(ang, seno))
#print("O ângulo de {} tem o COSSENO de {:.2f}".format(ang, coss))
#print("O ângulo de {} tem a TANGENTE de {:.2f}".format(ang, tang))