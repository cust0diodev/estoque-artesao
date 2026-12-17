"""Regras de estoque, venda e histórico permanente."""
class Inventory:
    def __init__(self): self.stock = {}; self.history = []
    def add(self, product, qty, price):
        self.stock[product] = {"qty": qty, "price": price}
        self.history.append(("entrada", product, qty))
    def sell(self, product, qty):
        if self.stock[product]["qty"] < qty: raise ValueError("estoque insuficiente")
        self.stock[product]["qty"] -= qty
        self.history.append(("venda", product, qty))
    def undo_sale(self, product, qty):
        """Venda errada: produto volta ao estoque e o historico registra."""
        self.stock[product]["qty"] += qty
        self.history.append(("venda_errada_corrigida", product, qty))
    def total_value(self):
        return round(sum(v["qty"] * v["price"] for v in self.stock.values()), 2)
