# Estoque Artesão

Aplicativo de estoque e vendas para artesãos que vendem peça única e lote pequeno. Começou porque caderno e planilha perdem justamente o que importa: o que vendeu, o que sobrou e quanto vale o estoque parado.

## O que aprendi com quem usa

A primeira versão escondia função importante em menu. Quem usa o app todo dia não achou — e função que a pessoa não encontra não foi entregue, por mais que o teste passe. Desde então:

- venda errada é botão visível, e corrigir devolve a peça ao estoque;
- histórico é permanente: excluir gera um registro novo, não apaga o rastro;
- busca e valor total em estoque ficam na tela inicial;
- sincronização entre aparelhos mostra o estado, para ninguém adivinhar se salvou.

## Arquitetura

- App Android com atualizador próprio: manifesto assinado, hash conferido antes de instalar e instalação só com o usuário autorizando.
- Backend de autenticação e sincronização em contêineres, atrás de HTTPS, com e-mail transacional.
- Assinatura mensal por webhook de pagamento: pagou, libera; atrasou, tem carência; cancelou, suspende sem apagar os dados de ninguém.
- Página de venda que explica inclusive o alerta de instalação fora da loja oficial, em vez de fingir que ele não existe.

## Rodando as regras de estoque

```bash
python3 -m unittest discover -s tests -v
```

## Estado atual

Este repositório guarda o desenho do produto e as regras centrais de estoque, venda e histórico. O aplicativo e o backend ficam em repositórios privados.
