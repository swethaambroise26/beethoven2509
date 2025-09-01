salaries=[]
salaries.append(3000)
salaries.append(6000)
salaries.append(9000)
print(salaries)
search=9000
index=0
I=0
for salary in salaries:
    if salary==search:
        index=I
        break
    I+=1
print(index)
salaries.remove(search)
print(salaries)
