fhand=open('mbox.txt','r') #returns a handle to manipulate the file!
count=0
for line in fhand:
    count=count+1
print('Line Count:',count) #prints the number of lines in the file!