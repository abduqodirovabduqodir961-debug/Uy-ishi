import random as r

son = r.randrange(0,100)
print(son)

ismlar = ['olim', 'anvar', 'hasan', 'husan']
ism = r.choice(ismlar)
print(ism)
print(r.choice(ism))

x = list(range(0,51,5))
print(x)
print(r.choice(x))

x = list(range(11))
print(x)
r.shuffle(x)
print(x)