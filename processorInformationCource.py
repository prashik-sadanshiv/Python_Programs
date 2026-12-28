# platform (OS) dependent program...
# 
import psutil           #ps means process and util means utility
import platform         # we get os detail using this module

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())
print("Physical cores : ", psutil.cpu_count(logical=False))
print("Logical cores : ", psutil.cpu_count(logical=True))



