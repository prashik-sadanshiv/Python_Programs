# platform (OS) dependent program...
# 
import psutil           #ps means process and util means utility
import platform         # we get os detail using this module

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())
print("Physical cores : ", psutil.cpu_count(logical=False))
print("Logical cores : ", psutil.cpu_count(logical=True))


RAM = psutil.virtual_memory()

print("Total RAM : ", RAM.total / (1024 ** 3), "GB")

HDD = psutil.disk_usage("/")
print("Total HDD : ", HDD.total / (1024 ** 3), "GB")
print("Used HDD : ", HDD.used / (1024 ** 3), "GB")
print("Free HDD : ", HDD.free / (1024 ** 3), "GB")



