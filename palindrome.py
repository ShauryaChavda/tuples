def p(a):
    e=len(a) -1
    s=0
    while(s<e):
        if (a[s]!= a[e]):
            return False
        s+=1
        e-=1
    return True
a=(1,2,3,4,5,6,7,6,5,4,3,2,1,8)
if (p(a)):
    print("the tuple is a palindrome")
else:
    print ("the tuple is not a palindrome")