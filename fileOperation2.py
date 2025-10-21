file = open("demo.txt", "r")
print("Reading first line...")
print(file.readline())
file.close()

file = open("demo.txt",  "r")
print("Reading multiple lines...")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()

file = open("demo.txt", "r")
print("Reading all lines...")
print(file.readlines())
file.close()

file = open("demo.txt", "r")
print("reading all lines...")
for line in file:
    print(line)
file.close()

