import pandas as pd

datalist = {
    'name': ['Sasha', 'Tanya', 'Natasha', 'Serega'],
    'age': [17, 45 , 45 ,34],
    'city': ['NY', 'LA', 'Moscow', 'Saint Petersburg']
}

table = pd.DataFrame(datalist)
print(table['city'])