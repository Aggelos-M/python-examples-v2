fhand=open('mbox.txt','r') #returns a handle to manipulate the file
#filename is a string that contains the name of the file we want to open
for line in fhand:
    line=line.rstrip() #removes the newline character from the end of the line          
    if line.startswith('From:'):
        print(line) #prints the lines that start with 'From:' 
          