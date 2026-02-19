# networkx permite crear y manipular grafos (nodos y aristas)
import networkx as nx
# matplotlib se usa para mostrar la visualización gráfica en pantalla
import matplotlib.pyplot as plt

# ─────────────────────────────────────────────
# FUNCIÓN PRINCIPAL: Búsqueda en Profundidad (DFS)
# Recibe el grafo, el nodo de inicio y el nodo objetivo
# Devuelve: el camino encontrado y el orden de visita
# ─────────────────────────────────────────────
def dfs(grafo, inicio, objetivo):

    # Conjunto que almacena los nodos ya visitados para no procesarlos dos veces
    visitados = set()

    # Pila (LIFO): cada elemento es una tupla (nodo_actual, camino_hasta_ese_nodo)
    # Arranca con el nodo inicial y un camino que solo contiene ese nodo
    pila = [(inicio, [inicio])]

    # Lista que registra el orden en que se van visitando los nodos
    recorrido = []

    # Mientras haya nodos pendientes en la pila, seguimos explorando
    while pila:

        # Sacamos el último nodo de la pila (comportamiento LIFO = profundidad)
        nodo, camino = pila.pop()

        # Si este nodo ya fue visitado, lo saltamos y pasamos al siguiente
        if nodo in visitados:
            continue

        # Marcamos el nodo como visitado
        visitados.add(nodo)

        # Lo agregamos al registro de recorrido en orden de visita
        recorrido.append(nodo)

        # Si encontramos el nodo objetivo, devolvemos el camino y el recorrido
        if nodo == objetivo:
            return camino, recorrido

        # Agregamos a la pila los vecinos no visitados
        # reversed() hace que se explore primero el vecino más a la izquierda
        for vecino in reversed(grafo[nodo]):
            if vecino not in visitados:
                # Guardamos el vecino junto con el camino acumulado hasta él
                pila.append((vecino, camino + [vecino]))

    # Si se vacía la pila sin encontrar el objetivo, devolvemos None
    return None, recorrido

# ─────────────────────────────────────────────
# DEFINICIÓN DEL GRAFO
# Representado como diccionario de adyacencia:
# cada clave es un nodo y su valor es la lista de nodos vecinos
# ─────────────────────────────────────────────
grafo = {
    1: [2, 3, 4],  # nodo 1 conectado con 2, 3 y 4
    2: [1, 5, 6],  # nodo 2 conectado con 1, 5 y 6
    3: [1, 6],     # nodo 3 conectado con 1 y 6
    4: [1, 7],     # nodo 4 conectado con 1 y 7
    5: [2, 8],     # nodo 5 conectado con 2 y 8
    6: [2, 3, 8],  # nodo 6 conectado con 2, 3 y 8
    7: [4, 9],     # nodo 7 conectado con 4 y 9
    8: [5, 6, 9],  # nodo 8 conectado con 5, 6 y 9
    9: [7, 8]      # nodo 9 conectado con 7 y 8
}

# Nodo desde donde empieza la búsqueda
start_node = 1
# Nodo que queremos encontrar
end_node = 9

# Ejecutamos DFS y obtenemos el camino encontrado y el orden de visita
camino, recorrido = dfs(grafo, start_node, end_node)

# ─────────────────────────────────────────────
# VISUALIZACIÓN DEL GRAFO CON NETWORKX
# ─────────────────────────────────────────────

# Creamos el objeto grafo de NetworkX a partir del diccionario de adyacencia
G = nx.Graph(grafo)

# Calculamos las posiciones de los nodos en pantalla (seed fija para que siempre salga igual)
pos = nx.spring_layout(G, seed=42)

# Dibujamos todos los nodos y aristas con color azul claro de base
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=2500, font_size=10)

# Pintamos el nodo inicial en VERDE para identificarlo visualmente
nx.draw_networkx_nodes(G, pos, nodelist=[start_node], node_color='green', node_size=2700)

# Pintamos el nodo destino en ROJO para identificarlo visualmente
nx.draw_networkx_nodes(G, pos, nodelist=[end_node], node_color='red', node_size=2700)

# Pintamos en NARANJA todos los nodos que DFS visitó durante la búsqueda
nx.draw_networkx_nodes(G, pos, nodelist=recorrido, node_color='orange', node_size=2500)

# Si se encontró un camino, resaltamos sus aristas en AZUL
if camino:
    # Construimos la lista de aristas del camino: (nodo1→nodo2), (nodo2→nodo3), etc.
    edges_in_path = [(camino[i], camino[i+1]) for i in range(len(camino)-1)]
    # Dibujamos esas aristas más gruesas y en azul
    nx.draw_networkx_edges(G, pos, edgelist=edges_in_path, edge_color='blue', width=3)

# Convertimos el recorrido a texto para mostrarlo en el título
recorrido_texto = " → ".join(str(n) for n in recorrido)

# Ponemos el título con info del recorrido y el camino encontrado
plt.title(f"DFS desde {start_node} hasta {end_node}\nRecorrido: {recorrido_texto}\nCamino encontrado: {camino}")

# Mostramos la ventana con el grafo dibujado
plt.show()