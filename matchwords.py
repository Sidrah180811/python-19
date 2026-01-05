def match_words(words):
    c= 0
    l1=[]

    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            c+=1
            l1.append(word)

    print("New list: ",l1)
    return c

count= match_words(["abc", "ccc", "bhb", "vil", "14321"])
print("The amount of matching words are: ",count)