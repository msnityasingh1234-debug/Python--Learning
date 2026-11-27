def gen():
    for i in range(33):
        yield i

g = gen()
for j in g:
    print(j)

print("======================================================================================")

def geen():
    for i in range(33):
        yield i

gg = geen()
print(next(gg))