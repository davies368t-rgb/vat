a = {"1":"a","2":"a","3":"c","4":"c","5":"a","6":"c","7":"b","8":"e","9":"test"}
b = input("what do you want to check the frequency of? ")
c=0

for i in a.values():
    if i == b:
        c=c+1

print("frequency of '"+b+"' in list 'a' is:",c)