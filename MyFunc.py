import pandas as pd
from PeopleList import people

def savePeople(people):
    data = [p.showInfo() for p in people]
    personDF = pd.DataFrame(data)
    personDF.to_csv("people.csv", index=False, encoding='utf-8')
    print(personDF)

savePeople(people)
print("File people.csv has been successfully created.")