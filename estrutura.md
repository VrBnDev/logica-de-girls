# 📂 Organização do Repositório

Este documento explica como organizar e adicionar soluções ao repositório Lógica de Girls.

Nosso objetivo é manter os códigos organizados, separados por participante e fáceis de encontrar.

## 1. Estrutura de pastas

O repositório segue esta organização:

```text
logica-de-girls/
│
├── README.md
├── ESTRUTURA.md
│
└── desafios/
    │
    ├── beecrowd/
    │   ├── iniciante/
    │   │   ├── 1001/
    │   │   │   ├── vitoria/
    │   │   │   │   └── solucao.py
    │   │   │   └── karol/
    │   │   │       └── solucao.c
    │   │   │
    │   │   └── 1002/
    │   │       └── vitoria/
    │   │           └── solucao.py
    │   │
    │   └── intermediario/
    │
    ├── cursos/
    │   └── nome-do-curso/
    │
    └── outros/
```

### Entendendo a organização

- **desafios:** diretório principal das atividades.
- **beecrowd:** soluções dos exercícios dessa plataforma.
- **iniciante/intermediario:** classificação dos desafios.
- **1001:** número identificador do exercício.
- **vitoria/amiga-1:** pasta individual de cada participante.
- **solucao.py:** arquivo contendo a resposta.

Cada participante possui sua própria pasta dentro do desafio. Assim, todas podem resolver o mesmo exercício usando linguagens ou estratégias diferentes.

## 2. Como adicionar uma solução?

Vamos imaginar que você resolveu o exercício 1001 do Beecrowd.

**Passo 1 — Localize o desafio**

Acesse:

```text
desafios/beecrowd/iniciante/1001/
```

Se a pasta ainda não existir, crie-a.

**Passo 2 — Crie sua pasta**

Dentro da pasta do exercício, crie uma pasta com seu nome ou usuário do GitHub.

Exemplo:

```text
1001/
└── seu-nome/
```

**Passo 3 — Adicione seu código**

Dentro da sua pasta, crie o arquivo da solução.

Exemplos:

- Python: `solucao.py`
- JavaScript: `solucao.js`
- C: `solucao.c`
- Java: `Main.java`
- C++: `solucao.cpp`

**Passo 4 — Faça o commit e envie suas alterações**

Depois de adicionar seu código:

```bash
git add .
git commit -m "feat: adiciona solução do Beecrowd 1001"
git push
```

Se estiver trabalhando pelo GitHub, também pode adicionar os arquivos diretamente pela interface web.

## 3. Padrão para nomear os arquivos

Utilize sempre o nome `solucao` seguido da extensão da linguagem.

| Linguagem | Arquivo |
|---|---|
| Python | solucao.py |
| JavaScript | solucao.js |
| Java | Main.java |
| C | solucao.c |
| C++ | solucao.cpp |
| C# | solucao.cs |

## 4. E se duas pessoas resolverem o mesmo exercício?

Não tem problema! Essa é justamente a ideia.

Exemplo:

```text
1001/
├── vitoria/
│   └── solucao.py
│
│
└── karol/
    └── solucao.py
```

Cada uma mantém seu código independente.

**Importante:** nunca coloque sua solução diretamente na pasta do desafio. Sempre crie primeiro sua pasta individual.

## 5. Padrão de commits

Para manter o histórico organizado, vamos utilizar mensagens simples:

| Situação | Exemplo |
|---|---|
| Nova solução | `feat: adiciona solução do exercício 1001` |
| Correção | `fix: corrige solução do exercício 1001` |
| Documentação | `docs: atualiza documentação` |
| Organização | `chore: organiza pastas dos desafios` |

## 6. Algumas boas práticas

- Não apague nem modifique o código de outra participante.
- Não envie arquivos temporários ou executáveis desnecessários.
- Procure manter cada desafio em sua respectiva pasta.
- Identifique corretamente a linguagem utilizada.
- Se quiser, adicione comentários explicando seu raciocínio.
- Se encontrar uma forma diferente de resolver, compartilhe!

---

**💜 Lembre-se:** o objetivo não é apenas conseguir passar nos testes, mas entender o problema, desenvolver o raciocínio e aprender com diferentes soluções.

Bons estudos e bons códigos!