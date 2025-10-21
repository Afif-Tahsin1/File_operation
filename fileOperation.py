file = open("demo.txt", "r")
print(file.read())#It will print all the text in the choosed file
file.close()

print("Read the code indivitually")
file = open("demo.txt", "r")
print(file.read(9))
file.close

