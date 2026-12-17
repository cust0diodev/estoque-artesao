import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from inventory import Inventory
class T(unittest.TestCase):
    def test_venda_e_correcao(self):
        inv = Inventory(); inv.add("vaso de cerâmica", 10, 25.0)
        inv.sell("vaso de cerâmica", 2); self.assertEqual(inv.total_value(), 200.0)
        inv.undo_sale("vaso de cerâmica", 2); self.assertEqual(inv.total_value(), 250.0)
        self.assertEqual([h[0] for h in inv.history],
                         ["entrada","venda","venda_errada_corrigida"])
    def test_sem_estoque(self):
        inv = Inventory(); inv.add("caneca esmaltada", 1, 10.0)
        with self.assertRaises(ValueError): inv.sell("caneca esmaltada", 2)
if __name__ == "__main__": unittest.main()
