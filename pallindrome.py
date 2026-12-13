def pallind(r):
    s=0
    e=-1
    while r[s] == r[e]:    
        if r[s] != r[e]:
            return False
        s+=1
        e-=1
        return True
print(pallind((1,2,3,3,2,1)))



