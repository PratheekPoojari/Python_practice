import numpy as np

array = np.array('A')

array_1 = np.array(['A','B','C'])

array_2 = np.array([['A','B','C'],
                    ['D', 'E', 'F'],
                    ['G', 'H', 'I']])

array_3 = np.array([[['A','B','C'], ['D', 'E', 'F'], ['G', 'H', 'I']],
                    [['J','K','L'], ['M', 'N', 'O'], ['P', 'Q', 'R']],
                    [['S','T','U'], ['V', 'W', 'X'], ['Y', 'Z', '_']]])

#print(array.ndim) # .ndim -> number of dimensions of the array.
#print(array_1.ndim)
#print(array_2.ndim)
#print(array_3.ndim)

#print(array.shape) # shows the arrangement of the array, via depth, rows, columns.
#print(array_1.shape)
#print(array_2.shape)
#print(array_3.shape)

#print(array_3[0][0][2]) # Chain Indexing

#print(array_3[1, 1, 1]) # Multi-Dimensional Indexing for Numpy arrays

word = array_3[1,2,0] + array_3[1,2,2] + array_3[0,0,0] + array_3[2,0,1] + array_3[0,2,1] + array_3[2,0,2]

print(word)
