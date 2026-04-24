s="azyxyyzaaaa"
q=["d","b","c","a","z","y",]

hash_list=[0]*26

for ch in s:
    ascii_value=ord(ch)
    index=ascii_value-97
    hash_list[index] +=1

for ch in q:
    ascci_value=ord(ch)
    index=ascci_value-97
    print(hash_list[index])

