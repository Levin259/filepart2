file=open('Hola.txt', 'r')
print("Reading first line..........")
print(file.readline())
file.close()

file=open('Hola.txt', 'r')
print("Reading three lines.........")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

file=open('Hola.txt', 'r')
print("Using for loop.........")
for line in file:
    print(line)
file.close()