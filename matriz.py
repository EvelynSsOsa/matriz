# esto es son solo algunos ejemplos de matriz para mis repos

import numpy as np 

#matriz de ceros
ventas = np.zeros ((5,12)) #5 vendedores 12 meses
ventas[0,0] # vendedor 0 en enero suma 3 ventas (por poner un ejemplo) 

#matriz de unos 
precios_base = np.array([100,200,300])
factores = np.ones(precios_base.shape) # precios_base.shape te devuelve una rreglo del tamaño de "precios_base "
factores[1]=1.10 # +10% en la 2da categoria 
precios_ajustados = precios_base * factores  

#matriz de unos 

# Datos originales
precios_base = np.array([100, 200, 300]) # aqui solo estamos metiendo una lista en un array para poderla manipular más facilmente 

# Factores iniciales
factores = np.ones(precios_base.shape)  # precios_base.shape te devuelve una rreglo del tamaño de "precios_base " [1., 1., 1.]

# Ajuste 1
factores[0] = 0.9   #en la posición 0 = 100, aplicamos el  10% descuento en primer producto
factores[1] = 1.15  #en la posicoón 1=200 aplicamos ek 15% aumento en segundo producto

precios_ajustados = precios_base * factores
print(precios_ajustados)  # [ 90. 230. 300.]







