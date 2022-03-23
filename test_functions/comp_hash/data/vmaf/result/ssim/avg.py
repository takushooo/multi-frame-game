import sys
import re

count = 0
vm_sum = 0
max = 0
min = 9999

fileobj = open(sys.argv[1], "r", encoding="utf_8")
while True:
    line = fileobj.readline()
    if line:
        count += 1
        result = line.find("All:")
        num = float(line[result+4:result+12])
        if num>max:
            max = num
        elif num<min:
            min = num
        vm_sum+=num
        #print(float(line[result+4:result+12]))
    else:
        print("max: "+str(max))
        print("avg: "+str(vm_sum/count))
        print("min: "+str(min))
        break