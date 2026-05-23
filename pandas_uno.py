'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
import pandas as pd
df = pd.DataFrame({
    'producto': ['A', 'B', 'C'],
    'ventas': [100, 200, 150],
    'precio': [10, 20, 15]
})

# Filtrar ventas > 100
df[df['ventas'] > 100]

# Calcular ingresos
df['ingresos'] = df['ventas'] * df['precio']

df2 = df.drop(columns=['producto'])
print(df)
print( df.loc[0,'ventas'] )