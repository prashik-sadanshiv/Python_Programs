
import ctypes

No1 = 10

No1_id = id(No1)

Retrived_data = ctypes.cast(No1_id, ctypes.py_object).value

print(Retrived_data)