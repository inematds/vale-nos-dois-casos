import json, sys, unittest
from pathlib import Path
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R))
import dois_casos as d

def a(s, n, c, v=True, nome="x"): return dict(nome=nome, se_acontece=s, se_nao_acontece=n, custo=c, da_para_desfazer=v)

class T(unittest.TestCase):
    def test_grupos(self):
        for acao, g in [(a(3,1,1),"faca-agora"),(a(3,1,2),"planeje"),(a(2,0,2),"espere-o-sinal"),(a(2,0,3),"nao-faca"),(a(2,0,1,False),"nao-faca"),(a(0,0,0),"tire-da-lista")]:
            self.assertEqual(d.grupo(acao), g, acao)
    def test_exemplo_cobre_todos_os_grupos(self):
        r = d.separar(json.loads((R/"exemplos/acoes.json").read_text()))
        self.assertTrue(all(r.values())); self.assertEqual(sum(map(len, r.values())), 11)
        self.assertIn("Sacar todo o dinheiro do banco", r["nao-faca"])
        self.assertIn("Guardar uma quantia pequena em dinheiro trocado", r["faca-agora"])
    def test_so_ajuda_se_nao_acontecer_nao_e_faca_agora(self):
        for c in range(4): self.assertEqual(d.grupo(a(0,1,c)), "tire-da-lista")
    def test_ordem(self):
        self.assertEqual(d.separar([a(1,1,1,nome="b"), a(3,3,0,nome="z")])["faca-agora"], ["z","b"])
    def test_recusa_nota_errada(self):
        for ruim in (a(4,0,0), a(True,0,0), a(1,0,0,"sim"), a(1,0,0,nome=" "), "texto"):
            with self.assertRaises(ValueError): d.separar([ruim])
    def test_recusa_lista_vazia(self):
        for x in ([], {}):
            with self.assertRaises(ValueError): d.separar(x)
    def test_arquivo_que_nao_existe(self): self.assertEqual(d.main(["/nao/existe.json"]), 2)

if __name__ == "__main__": unittest.main()
