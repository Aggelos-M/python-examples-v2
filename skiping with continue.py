fhand=open('mbox.txt','r') #returns a handle to manipulate the file
#filename is a string that contains the name of the file we want to open
for line in fhand:
    if line.rstrip() == '': #checks if the line is empty after removing the newline character          
        continue #skips the rest of the code in the loop and goes to the next iteration of the loop 
    if not line.startswith('From:'):
        continue #skips the rest of the code in the loop and goes to the next iteration of the loop 
    print(line) #prints the lines that start with 'From:'
    