# Autor base: Mahdi Hassanzadeh
# Adaptado para grafo dirigido y ciudad destino 'Arequipa' con imagen de fondo

import queue
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

# Obtener heurísticas desde archivo
def getHeuristics():
    heuristics = {}
    with open('heuristics.txt') as f:
        for line in f:
            node, h = line.split()
            heuristics[node] = int(h)
    return heuristics

# Obtener ubicaciones de las ciudades
def getCity():
    city = {}
    citiesCode = {}
    with open('cities.txt') as f:
        j = 1
        for line in f:
            parts = line.split()
            city[parts[0]] = [int(parts[1]), int(parts[2])]
            citiesCode[j] = parts[0]
            j += 1
    return city, citiesCode

# Crear grafo dirigido desde archivo
def createGraph():
    graph = {}
    with open('citiesGraph.txt') as f:
        for line in f:
            from_city, to_city, cost = line.split()
            if from_city in graph:
                graph[from_city].append([to_city, cost])
            else:
                graph[from_city] = [[to_city, cost]]
    return graph

# Greedy Best First Search
def GBFS(heuristics, graph, startNode="Tumbes", goalNode="Arequipa"):
    priorityQueue = queue.PriorityQueue()
    priorityQueue.put((heuristics[startNode], startNode))
    path = []

    while not priorityQueue.empty():
        current = priorityQueue.get()[1]
        path.append(current)
        if current == goalNode:
            break
        priorityQueue = queue.PriorityQueue()
        if current in graph:
            for neighbor in graph[current]:
                if neighbor[0] not in path:
                    priorityQueue.put((heuristics[neighbor[0]], neighbor[0]))
    return path

# A* Search
def Astar(heuristics, graph, startNode="Tumbes", goalNode="Arequipa"):
    priorityQueue = queue.PriorityQueue()
    distance = 0
    path = []
    priorityQueue.put((heuristics[startNode] + distance, [startNode, 0]))

    while not priorityQueue.empty():
        current = priorityQueue.get()[1]
        path.append(current[0])
        distance += int(current[1])
        if current[0] == goalNode:
            break
        priorityQueue = queue.PriorityQueue()
        if current[0] in graph:
            for neighbor in graph[current[0]]:
                if neighbor[0] not in path:
                    cost = heuristics[neighbor[0]] + int(neighbor[1]) + distance
                    priorityQueue.put((cost, neighbor))
    return path

# Dibujar mapa con imagen de fondo

def drawMap(city, gbfs, astar, graph):
    img = mpimg.imread("mapa.jpg")  # Asegúrate de que la imagen esté en la misma carpeta
    fig, ax = plt.subplots()
    ax.imshow(img, extent=[600, 1200, 400, 950]) 
     # Ajustar según tus coordenadas reales
    ax.set_xlim(600, 1200)
    ax.set_ylim(400, 950)
    for name, coord in city.items():
        ax.plot(coord[0], coord[1], "ro")
        ax.annotate(name, (coord[0] + 5, coord[1]))
        if name in graph:
            for neighbor in graph[name]:
                dest = city[neighbor[0]]
                ax.plot([coord[0], dest[0]], [coord[1], dest[1]], "gray")

    for i in range(len(gbfs) - 1):
        first = city[gbfs[i]]
        second = city[gbfs[i + 1]]
        ax.plot([first[0], second[0]], [first[1], second[1]], "green")

    for i in range(len(astar) - 1):
        first = city[astar[i]]
        second = city[astar[i + 1]]
        ax.plot([first[0], second[0]], [first[1], second[1]], "blue")

    ax.errorbar(1, 1, label="GBFS", color="green")
    ax.errorbar(1, 1, label="A*", color="blue")
    ax.legend(loc="lower left")
    plt.title("Rutas desde Tumbes hasta Arequipa sobre mapa del Perú")
    plt.show()

# Ejecutar programa

def main():
    heuristic = getHeuristics()
    graph = createGraph()
    city, _ = getCity()

    gbfs = GBFS(heuristic, graph)
    astar = Astar(heuristic, graph)

    print("🔎 Comparando algoritmos desde Tumbes hasta Arequipa:")
    print("Greedy (GBFS):", gbfs)
    print("A*           :", astar)

    drawMap(city, gbfs, astar, graph)

if __name__ == "__main__":
    main()