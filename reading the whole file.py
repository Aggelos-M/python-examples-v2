fhand=open('mbox.txt','r') #returns a handle to manipulate the file
inp=fhand.read() #reads the whole file and returns it as a string
print(len(inp)) #prints the number of characters in the file!
fhand.close() #closes the file handle
