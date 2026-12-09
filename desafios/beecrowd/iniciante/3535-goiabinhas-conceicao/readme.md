# 🧙‍♂️ 3535 — Goiabinhas da Dona Conceição

**Plataforma:** Beecrowd  
**Problema:** [3535 - Goiabinhas da Dona Conceição](https://judge.beecrowd.com/pt/problems/view/3535)  
**Nível:** Iniciante - Nível 2
**Tempo limite:** 1 segundo

## 📖 Enunciado

Um doce muito gostoso e adorado no Brasil é a tradicional goiabinha. Dona Conceição é famosa por sua receita e, sempre que vai prepará-la, chama seu filho Lucas Caruzo para ajudar a empacotar.

Caruzo pega um punhado de goiabinhas e coloca em um pacote, enfileirando-os lado a lado conforme vai os montando. No entanto, Dona Conceição é muito rigorosa com o controle da sua produção e, de tempos em tempos, faz uma pergunta a Caruzo: "Quantas goiabinhas temos no total se somarmos todos os pacotes do pacote L até o pacote R?"

Como são muitos pacotes e Dona Conceição faz várias perguntas durante o dia, contar pacote por pacote vai demorar demais e atrasar as entregas. Você pode ajudar Caruzo a criar um programa que responda instantaneamente às perguntas de sua mãe?

## 📥 Entrada

- A primeira linha contém dois inteiros N e Q (1 ≤ N, Q ≤ 10⁵), representando, respectivamente, a quantidade de pacotes montados e o número de perguntas feitas por Dona Conceição.

- A segunda linha contém N inteiros A₁, A₂, ..., An (1 ≤ Aᵢ ≤ 10⁴), em que Aᵢ representa a quantidade de goiabinhas contidas no i-ésimo pacote.

- As próximas Q linhas contêm dois inteiros L e R (1 ≤ L ≤ R ≤ N), representando o intervalo da pergunta de Dona Conceição, do pacote de índice L ao pacote de índice R, inclusive.

## 📤 Saída

Para cada pergunta, imprima uma única linha contendo a quantidade total de goiabinhas no intervalo L, R.

## 🧪 Exemplos

### Exemplo 1

**Entrada:**
```text
5 3
10 15 5 20 10
1 3
2 4
1 5
```

**Saída:**
```text
30
40
60
```

### Exemplo 2

**Entrada:**
```text
10 10
88 14 5 21 39 68 12 47 95 86
1 5
3 4
5 9
10 10
3 8
8 10
3 9
1 9
8 8
4 5
```

**Saída:**
```text
167
26
261
86
192
228
287
389
47
60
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

🔗 [Acessar o desafio original no Beecrowd](https://judge.beecrowd.com/pt/problems/view/3535)