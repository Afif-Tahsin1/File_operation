# Program to remove lines starting with any prefix

file1 = open('demo.txt', 'r')
file2 = open('Updated.txt', 'w')  # writing mode can create a new file if it doesn't exist

# reading each line from original text file
for line in file1.readlines():
    # writing lines that do NOT start with "What"
    if line.startswith('What'):
        file2.write(line)

# close and save the files
file1.close()
file2.close()




# Program to remove lines starting with any prefix

file1 = open('demo.txt', 'r')
file2 = open('Updated2.txt', 'w')  # writing mode can create a new file if it doesn't exist

# reading each line from original text file
for line in file1.readlines():
    # writing lines that do NOT start with "What"
    if line.startswith('Answer'):
        file2.write(line)

# close and save the files
file1.close()
file2.close()

