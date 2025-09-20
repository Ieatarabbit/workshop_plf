# -*- coding: utf-8 -*-
"""
Created on Sun Nov 27 08:34:53 2022

@author: u0143592
"""

import pandas as pd
import numpy as np
from Daily_milk_yield import DMY_cal
from Lactation_curve import Lactation_curve
import matplotlib.pyplot as plt

my_disease = pd.read_csv('https://raw.githubusercontent.com/Ieatarabbit/data-visualization/main/my_disease.csv')

data = my_disease[['lactation_id','dim','tmy', 'mylf', 'myrf', 'mylr', 'myrr','mi']] 
data = data.sort_values(by =['dim'])
b = int(max(data['dim']))
a = int(min(data['dim']))
xnew = np.arange(a+1, b+1,1)
df = pd.DataFrame(xnew)
df['lactation_id'] = data['lactation_id'].iloc[0]
df = df.rename(columns = {0:'dim'})
for k in ['tmy', 'mylf', 'myrf', 'mylr', 'myrr']:
    modelk = DMY_cal(data,k)
    modelk.DMY_interpolation()
    dg = modelk.data_in
    df[k] = dg[k+'_r'] 
    df.fillna(0,inplace=True)
    modelk = Lactation_curve(df,k)
    modelk.test()
    predict = pd.DataFrame(modelk.pre_curve)
    name2 = k + '_predict'
    predict.columns = [name2]
    df = pd.concat([df,predict],axis = 1)

plt.figure(figsize=(12,6))
plt.scatter(df['dim'],df['tmy'],color='navy', s= 10)
plt.plot(df['dim'],df['tmy'],color= 'grey', alpha = 0.5)
plt.plot(df['dim'],df['tmy_predict'],color= 'darkred')
plt.xlabel('Days in milk',fontsize = 15)
plt.ylabel('Daily milk yield',fontsize = 15)













