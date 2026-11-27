def fun(n):
    return lambda a : a*n

sfun = fun(2)
tfun = fun(3)
print(sfun(11))
print(tfun(11))

print("======================================================================================")