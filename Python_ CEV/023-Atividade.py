num = int (input("Imforme um número: "))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10 
m = num // 1000 % 10
print("Analisando o número {}".format(num))
print("Unidade: {}".format(u))
print("Dezena: {}".format(d))
print("Centena: {}".format(c))
print("Milhar: {}".format(m))

#num = int (input("Imforme um número: "))
#print("Analisando o número {}".format(num))
#print("Unidade: {}".format(num // 1 % 10))
#print("Dezena: {}".format(num // 10 % 10))
#print("Centena: {}".format(num // 100 % 10))
#print("Milhar: {}".format(num // 1000 % 10))