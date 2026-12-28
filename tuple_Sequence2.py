#tuple is the immutable which shows in this code not able to assign new 
#variable or update the element's from the tuple
# not able to append
Data = (10,20,30,40)

print("Before Updation in tuple",Data)

# Data[0] = 11    #it is the runtime error which will show error at runtime.
# Data[1] = 21
Data.append(50)

print("After Updation in tuple",Data)
