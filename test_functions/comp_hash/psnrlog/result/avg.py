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
        result = line.find("psnr_avg:")
        #print(line[result+9:result+14])
        num = float(line[result+9:result+14])
        if num>max:
            max = num
        elif num<min:
            min = num
        vm_sum+=num
        #print(float(line[result+4:result+12]))
    else:
        #print("avg: "+str(vm_sum/count))
        if max-vm_sum/count >= min-vm_sum/count:
            print(','+str(vm_sum/count)+','+str(max-vm_sum/count))
            # print("err: "+str(max-vm_sum/count))
        else:
            print(','+str(vm_sum/count)+','+str(min-vm_sum/count))
            #print("err: "+str(min-vm_sum/count))
        break