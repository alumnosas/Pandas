'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
import pandas as pd
import numpy as np

df2 = pd.DataFrame(
    np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), columns=["a", "b", "c"]
)

df = df2[["a","b"]]

# print(df.head())

# print( df2[ df2['a'] > 2 ] )

df2['nueva col a * b'] = df2['a'] * df2['b']

# print(df2)

# print ( df2.describe() )
print ( df2.shape )
print ( df2.columns )
print ( df2.dtypes )
print ( df2[['a','b']].value_counts() )

df2.set_index("id", inplace=True)
print(df2)
