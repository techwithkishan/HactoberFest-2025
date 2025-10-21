# Consider int val=0xCAFE; Write expressions using bitwise operators that do the following:
# 1. test if at least three of last four bits (LSB) are on
# 2. reverse the byte order (i.e., produce val=0xFECA)
# 3. rotate four bits (i.e., produce val=0xECAF)

val=0xCAFE
last4 = val & 0xF
c=0
for i in range(4):
 if (last4>>i)&1:
  c+=1
if c>=3:
 print("Atleast 3 bits on")
else:
 print("Less than 3 bits on")

reverse=((val & 0xF0)<<8)|((val>>4)&0x0F0F)
print("rev:",hex(reverse))

rot=((val>>4)&0xFFFF)|(val<<12)
print("rot:",hex(rot))
