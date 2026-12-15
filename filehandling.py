with open("test.txt","w") as f:
    f.write("Hello i am Prajwal \n")
    f.write("Hello i am Prajwal \n")
    f.write("Hello i am Prajwal \n")
    f.write("Hello i am Prajwal ")
    
with open("test.txt","r") as f:
    
    content=f.read()
    print(content)
    '''lines=f.readlines()
        for line in lines:
            print(line)'''
    
    
    
    