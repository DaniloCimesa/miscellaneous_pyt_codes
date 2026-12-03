
#v1
def isAnagram(x1, x2):
    if len(x1) != len(x2):
        print('Strings are not the same length')
        return False
    return sorted(x1) == sorted(x2)

#v2
def isAnagram(s,t):
    if len(s) != len(t):
        return False
    count = {}
    for c in s:
        count[c] = count.get(c, 0) + 1
    for c in t:
        count[c] = count.get(c, 0) - 1
        if count[c] < 0:
            return False
    return True

print(isAnagram("danilo", "olinad"))