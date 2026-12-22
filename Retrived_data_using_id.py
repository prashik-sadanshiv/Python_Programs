
import ctypes

data = "Hello, Python!"
obj_id = id(data)

# Retrieve the value using the memory address
retrieved_data = ctypes.cast(obj_id, ctypes.py_object).value 


print(retrieved_data)  # Output: Hello, Python!
