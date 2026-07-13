import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._nodes = []
        self._idMap = {}


    def getDateRange(self):
        return DAO.getDateRange()
    def getCategories(self):
        return DAO.getCategories()

    def buildGraph(self, category, date1, date2):
        self._graph.clear()
        self._nodes = DAO.getAllNodes(category)

        for n in self._nodes:
            self._idMap[n.product_id] = n
        self._graph.add_nodes_from(self._nodes)

        archi = DAO.getAllEdges(category, date1, date2)

        for id1, id2, peso1, peso2 in archi:
            p1 = self._idMap[id1]
            p2 = self._idMap[id2]

            peso = peso1 + peso2

            if peso1>peso2:
                self._graph.add_edge(p1, p2, weight=peso)
            elif peso1<peso2:
                self._graph.add_edge(p2, p1, weight=peso)
            else:
                self._graph.add_edge(p1, p2, weight=peso)
                self._graph.add_edge(p2, p1, weight=peso)



    def getNumNodes(self):
        return len(self._nodes)

    def getNumEdges(self):
        return len(self._graph.edges)

    def getBestProdotti(self):

        risultati = []
        for nodo in self._graph.nodes():
            peso_uscente = self._graph.out_degree(nodo, weight='weight')
            peso_entrante = self._graph.in_degree(nodo, weight='weight')

            differenza = peso_uscente - peso_entrante

            risultati.append((nodo, differenza))

        # L'istruzione key=lambda x: x[1] dice a Python di ordinare in base al secondo elemento della tupla (cioè la 'differenza')
        risultati.sort(key=lambda x: x[1], reverse=True)

        return risultati[:5]