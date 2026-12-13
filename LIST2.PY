def listofwords(words):
    ctr=0
    result=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            ctr+=1
            result.append(word)     
    if len(words)>1 and words[0]==words[-1]:
        ctr+=1   
        result.append(words[0])
    
        
        
