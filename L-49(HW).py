print("Diffrent modes in File Handling \n\n")
print("Read modes \n")
file1 = open('Codingal.txt', 'r')
file1.read()
print('\n')
file1.read(17)
print('\n')
file1.readline()
file1.readline()
file1.readline()
file1.readline()
file1.readline()
print('\n')
file1.readlines()
print('\n\n')
file1.close()

print("Write Mode \n")
file1 = open('Codingal.txt', 'r')
file2 = open('Codingal_2.txt', 'w')

file2.write(file1.read())
file2.close()

print("Append Mode \n")
file1 = open('Codingal.txt', 'r')
file2 = open('Condingal_2.txt', 'a')

file2.write(file1.read())
file2.close()

print("Operations on file using loops \n")
file1 = open('Codingal.txt', 'r')
for i in file1:
    print(i)

print("With function \n")
with open('Codingal.txt', 'r') as f1:
    f1.readline()
f1.close()

print("Split function \n")
with open('Codingal_2.txt', 'r') as f2:
    data = f2.readlines()
    for i in data:
        i.split()
f2.close()

print("Creating a new file and checking if it's there or not \n\n")
new_file = open('Myfile.txt', 'x')

import os
if os.path.exists("Myfile.txt"):
    print("File exists!")
else:
    print("File doesn't exist!")
new_file.close()

print("Deleting the file and folder\n")
os.remove("Hello.txt")

os.rmdir("Codingal")