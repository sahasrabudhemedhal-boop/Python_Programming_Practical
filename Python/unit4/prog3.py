#file handling program 

try:
    f=open("test.txt","r")

    print("File name:",f.name)
    print("File mode:",f.mode)

    #read()

    print("Contents in the file are:")
    print(f.read())

    print("Contents in the file are:")
    print(f.readline())

    print("Contents in the file are:")
    print(f.readlines())

    #tell() method returns the current position of the file pointer
    print("Current file position is:", f.tell())

    # Using seek()
    # this method moves the file cursor
    #  to a specific position
    f.seek(0)
    print("\nAfter seek():", f.tell())

except Exception as e:
    print("Error:", e)

else:
    print("File opened successfully")

finally:
    f.close()






