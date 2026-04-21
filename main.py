from utils.generic  import *
import matplotlib.pyplot as plt
import pandas as pd

data = pd.read_csv('data.csv', sep=';')
data = data.drop(columns=['Հանրահաշվի քննության արդյունքներ (04.06.2025)','ԱԲ քննության արդյունքներ (18.06.2025)'])
print(mean_array(data['Python-ի քննության արդյունքներ (11.06.2025)']))
maxp = min_max(data['Python-ի քննության արդյունքներ (11.06.2025)'])
print(maxp["min"],maxp["max"])
names = get_column(data,'Աշակերտի անուն ազգանուն հայրանուն')
marks = get_column(data,'Python-ի քննության արդյունքներ (11.06.2025)')
print(f'լավագույն աշակերտ -- {names[maxp["max_index"]]}')
plt.barh(names, marks)
plt.show()