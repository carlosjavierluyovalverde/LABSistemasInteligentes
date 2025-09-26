Lo que hice fue adaptar el código para que funcione con ciudades del Perú. En vez de usar "Bucarest" como ciudad destino, lo cambié a **Arequipa**. También fijé que siempre se empiece desde **Tumbes**, así ya no se le pregunta al usuario de dónde quiere comenzar.

Otra cosa importante fue que el grafo ahora es **dirigido**, o sea, las rutas van solo en un sentido. Por ejemplo, de Tumbes puedes ir a Trujillo, pero no necesariamente al revés. Para eso cambié cómo se arma el grafo y solo se agrega la arista en una dirección (línea modificada en `createGraph()` del nuevo código):

```python
graph[from_city] = [[to_city, cost]]
```

puse una **imagen la iamgen mapa del Perú**. Para eso usé esta línea:

```python
img = mpimg.imread("mapa.jpg")
```

Y luego ajusté los límites del gráfico para que las ciudades encajen bien:

```python
ax.imshow(img, extent=[600, 1200, 400, 950])
```

También modifiqué las **coordenadas** de las ciudades para que calcen con el mapa usando las coordenadas que me brinda al generarse eñ plano . Por ejemplo:

```
Tumbes 708 845
Arequipa 1080 469
```

Sobre las **heurísticas**, las cambié para que no pasara el caso donde GBFS y A\* daban exactamente el mismo camino. Aumenté algunos valores para “engañar” al GBFS. Por ejemplo, a Trujillo le puse un valor alto a propósito:

```txt
Trujillo 950
```

Esto hace que GBFS elija Trujillo por creer que está más cerca del objetivo, pero en verdad no lo está. En cambio, A\* considera también el costo real del camino, así que no se deja llevar por esa trampa.
