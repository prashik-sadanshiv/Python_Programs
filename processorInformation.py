# platform (OS) dependent program...
# 
# import psutil           #ps means process and util means utility
import platform         # we get os detail using this module

print("Processor : ", platform.processor())
print("Architecture : ", platform.machine())
