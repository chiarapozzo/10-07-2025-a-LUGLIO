import datetime

import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def handleCreaGrafo(self, e):
        categoria = self._view._ddcategory.value
        date1 = self._view._dp1.value
        date2 = self._view._dp2.value

        if categoria is None:
            self._view.create_alert("Selezionare una categoria")
            return

        self._model.buildGraph(categoria, date1, date2)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Date selezionate"))
        self._view.txt_result.controls.append(ft.Text(f"Start date: {date1}"))
        self._view.txt_result.controls.append(ft.Text(f"End date: {date2}"))
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato: "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.getNumNodes()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.getNumEdges()}"))
        self._view._page.update()


    def handleBestProdotti(self, e):
        top5 = self._model.getBestProdotti()

        # Stampo i risultati
        self._view.txt_result.controls.append(ft.Text("I 5 prodotti più venduti sono:"))
        for p in top5:
            self._view.txt_result.controls.append(ft.Text(f" {p[0]} - score = {p[1]}"))
            self._view.update_page()

    def handleCercaCammino(self, e):
        pass



    def setDates(self):
        first, last = self._model.getDateRange()

        self._view._dp1.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp1.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp1.current_date = datetime.date(first.year, first.month, first.day)

        self._view._dp2.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp2.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp2.current_date = datetime.date(last.year, last.month, last.day)
        self._view._page.update()

    def fillDDCategories(self):
        categorie = self._model.getCategories()
        for c in categorie:
            self._view._ddcategory.options.append(ft.dropdown.Option(c))
        self._view._page.update()
