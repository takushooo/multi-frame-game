log = 'ssssssssssssssssssssssssssssssssssssssssssssfffffffffffffffffffffffffffffffffffffffffffffffffffffffffddddddddddddddddddddddddddddddddsfssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssffffffffffffffffffdffffffffffffffffffffffffffffffffffffffffffffdfffffffffffffffffffffffffffffffffffffffffffffffffffsdsdsdsssssssssssssssss'

#keydetect = ['ss', 'dd', 'ff', 'sd', 'sf', 'ds', 'df', 'fs', 'fd']
ss = 0
dd = 0
ff = 0
sd = 0
sf = 0
ds = 0
df = 0
fs = 0
fd = 0

for i in range(len(log)-1):
    tmp = log[i:i+2]
    if tmp == 'ss':
        ss += 1
    elif tmp == 'dd':
        dd += 1
    elif tmp == 'ff':
        ff += 1
    elif tmp == 'sd':
        sd += 1
    elif tmp == 'sf':
        sf += 1
    elif tmp == 'ds':
        ds += 1
    elif tmp == 'df':
        df += 1
    elif tmp == 'fs':
        fs += 1
    elif tmp == 'fd':
        fs += 1

print('###### stop ######')
print('stop to stop: '+str(dd/(dd+ds+df)))
print('stop to left: '+str(ds/(dd+ds+df)))
print('stop to right: '+str(df/(dd+ds+df)))

print('\n###### left ######')
print('left to stop: '+str(sd/(sd+ss+sf)))
print('left to left: '+str(ss/(sd+ss+sf)))
print('left to right: '+str(sf/(sd+ss+sf)))

print('\n###### right ######')
print('right to stop: '+str(fd/(fd+fs+ff)))
print('right to left: '+str(fs/(fd+fs+ff)))
print('right to right: '+str(ff/(fd+fs+ff)))
