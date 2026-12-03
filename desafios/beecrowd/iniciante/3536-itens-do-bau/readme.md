# 🧙‍♂️ 3536 — Itens do baú

**Plataforma:** Beecrowd  
**Problema:** [3536 - Itens do baú](https://judge.beecrowd.com/pt/problems/view/3536)  
**Nível:** Iniciante  
**Tempo limite:** 1 segundo

## 📖 Enunciado

Geraldo é um bruxo que costuma ajudar camponeses em tarefas envolvendo criaturas místicas. Durante suas aventuras, encontra baús contendo objetos mágicos.

Os baús podem conter apenas quatro tipos de itens:

- 🏹 arco
- 🛡️ escudo
- ⚔️ espada
- 🧪 pocao

Geraldo precisa contabilizar quantas vezes cada item foi encontrado.

Sua tarefa é ler os itens encontrados e apresentar a quantidade de cada um deles.

## 📥 Entrada

- A primeira linha contém um inteiro `N` (1 ≤ N ≤ 100), indicando a quantidade total de itens.
- As próximas `N` linhas contêm o nome de um item: `arco`, `escudo`, `espada` ou `pocao`.

## 📤 Saída

Imprima quatro linhas, contendo o nome do item e a quantidade encontrada, separados por um espaço.

A ordem deve ser exatamente:

1. arco
2. escudo
3. espada
4. pocao

Mesmo que algum item não apareça, ele deverá ser exibido com quantidade zero.

## 🧪 Exemplos

### Exemplo 1

**Entrada:**
```text
2
arco
espada
```

**Saída:**
```text
arco 1
escudo 0
espada 1
pocao 0
```

### Exemplo 2

**Entrada:**
```text
7
espada
pocao
escudo
pocao
espada
pocao
arco
```

**Saída:**
```text
arco 1
escudo 1
espada 2
pocao 3
```

## 💡 Conceitos praticados

- Entrada de dados
- Contadores
- Estruturas condicionais
- Dicionários ou estruturas de dados equivalentes
- Laços de repetição

## 👩‍💻 Soluções das participantes

Cada participante deve adicionar sua solução em sua própria pasta, seguindo a estrutura definida no arquivo principal `ESTRUTURA.md`.

| Participante | Linguagem |
|---|---|
| Vitória | Python |
| Karol | Python |

*Esta tabela pode ser atualizada conforme as soluções forem adicionadas.*

---

🔗 [Acessar o desafio original no Beecrowd](https://judge.beecrowd.com/pt/problems/view/3536)