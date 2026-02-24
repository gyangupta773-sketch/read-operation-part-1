#open file and read its content
file = open('sample.txt', 'r')
print(file.read)
file.close

#open file and read its beginning 8 characters
file = open('sample.txt', 'r')
print("\n Read in parts \n")
print(file.read(8))
file.close

#append your age and name in your file
file = open('sample.txt', 'r')
file.write(" I have heard that you are strong.")
file.close