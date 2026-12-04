string="!!! the one Can change Whole life !!!"

print(string.lower())
print(string.upper())
print(string.capitalize())
print(string.rstrip("!"))
print(len(string))
print(string.split(" "))
print(string.center(50))
print(string.count("n"))
print(string.endswith("life"))
print(string.endswith('!'))
print(string.find("change"))
print(string.endswith("Can ",4,16))
print(string.isalnum()) # whole string should contain A-Z a-z 0-9
print(string.isalpha()) # whole string should contain A-Z a-z
print(string.islower())
print(string.isprintable())
print(string.isupper())
print(string.istitle())
print(string.title())
print(string.isspace())
print(string.swapcase())

sl_ice="Is who can make whole life"

print(sl_ice[::-1])         #revers
print(sl_ice[1:6])          #s who
print(sl_ice[:3])           # Is 
print(sl_ice[-3:])          # ife
print(sl_ice[:-1])          # remove last letter
print(sl_ice[1:-1])         # remove 1st and last letter
print(sl_ice[::3])          # print after every 3
print(sl_ice[::-3])         # print from backword 
print(sl_ice[2:9][::-1])    # revers every pice 
print(sl_ice[:])            # copy whole string