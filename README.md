# Currículo ATS para vagas internacionais

Monte um currículo **em inglês**, que os robôs de recrutamento (ATS) leem sem erro, usando **uma IA grátis** (ChatGPT, Gemini, Claude, DeepSeek...) para te entrevistar e escrever o texto. O PDF é gerado com LaTeX ([Tectonic](https://tectonic-typesetting.github.io)) a partir de um template de uma coluna testado para tirar nota máxima nas checagens de leitura de ATS.

Você **não precisa saber LaTeX**. A IA escreve, você só copia e cola.

```
 Você responde perguntas  ->  IA escreve o resume.tex  ->  Tectonic gera o PDF  ->  checador dá a nota
```

Veja como fica um currículo pronto: [`examples/example-resume.pdf`](examples/example-resume.pdf) (pessoa fictícia).

---

## O que tem aqui

| Arquivo | Para que serve |
|---|---|
| `PROMPT.md` | O texto que você cola na IA. Ela vira um recrutador e te entrevista. |
| `QUESTIONARIO.md` | Perguntas para você responder antes (opcional, economiza tempo). |
| `resume.tex` | **Seu currículo.** Começa em branco, com campos `<<...>>`. |
| `examples/` | Um currículo de exemplo preenchido, para referência. |
| `scripts/install.*` | Instala tudo que precisa (Tectonic + Python + pypdf). |
| `scripts/build.*` | Gera o PDF e roda a checagem ATS (nota de 0 a 100). |
| `scripts/check_ats.py` | Lê o PDF do jeito que um ATS lê e aponta problemas. |
| `AGENTS.md` | Instruções para IAs que mexem nos arquivos (Gemini CLI, Copilot, Cursor). |

---

## Escolha o seu caminho

- **Caminho A: você conversa com a IA no navegador** e copia e cola o resultado. Funciona com qualquer IA grátis.
- **Caminho B: IA que edita os arquivos sozinha** (Gemini CLI grátis). Para quem já usa terminal.

Nos dois, o PDF é gerado no seu computador com o Tectonic.

---

## Passo 1: Baixe o repositório

Instale o [Git](https://git-scm.com/downloads) e rode:

```bash
git clone https://github.com/LeoZanini/curriculo-ats-internacional.git meu-curriculo
cd meu-curriculo
```

Sem Git? Clique no botão verde **Code** > **Download ZIP** nesta página e extraia a pasta.

> Quer guardar seu currículo no seu GitHub? Clique em **Use this template** > **Create a new repository**, marque **Private** (seu currículo tem telefone e email) e clone o **seu** repositório em vez deste.

---

## Passo 2: Instale as dependências

O instalador coloca o **Tectonic** (compilador LaTeX que baixa sozinho só o que precisa, sem instalar 5 GB de TeX), confere o **Python** e cria um ambiente com o **pypdf** para o checador ATS.

**Windows** (PowerShell, dentro da pasta do repositório):
```powershell
powershell -ExecutionPolicy Bypass -File scripts\install.ps1
```
Se ele instalar o Python, feche o terminal, abra outro e rode de novo.

**macOS / Linux:**
```bash
bash scripts/install.sh
```

Teste com o exemplo (deve aparecer `NOTA TECNICA: 100/100`):
```powershell
powershell -ExecutionPolicy Bypass -File scripts\build.ps1 examples\example-resume.tex   # Windows
```
```bash
bash scripts/build.sh examples/example-resume.tex                                       # macOS / Linux
```

> A primeira compilação demora 1 a 2 minutos porque o Tectonic baixa as fontes. Depois é rápido.

<details>
<summary>Instalação manual, se o script falhar</summary>

- **Tectonic:** Windows: baixe o `tectonic-...-x86_64-pc-windows-msvc.zip` em [releases](https://github.com/tectonic-typesetting/tectonic/releases/latest), extraia e coloque a pasta no PATH. macOS: `brew install tectonic`. Linux: `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh` e mova o `tectonic` para `~/.local/bin`. Outras opções: [guia oficial](https://tectonic-typesetting.github.io/book/latest/installation/).
- **Python 3.10+:** [python.org](https://www.python.org/downloads/) (no Windows, marque "Add python.exe to PATH").
- **pypdf:** `python -m pip install pypdf`
- **pdftotext** (opcional, segundo leitor de PDF para a checagem): pacote `poppler` (`brew install poppler`, `sudo apt install poppler-utils`, no Windows já vem dentro do Git Bash).
</details>

---

## Passo 3: Converse com a IA

Qualquer IA grátis serve. Boas opções: [ChatGPT](https://chatgpt.com), [Gemini](https://gemini.google.com) ou [Google AI Studio](https://aistudio.google.com) (grátis, aguenta textos longos), [Claude](https://claude.ai), [DeepSeek](https://chat.deepseek.com).

1. **(Opcional, recomendado)** Preencha o `QUESTIONARIO.md` com calma, em português. Coloque números sempre que puder.
2. Abra o `PROMPT.md`, copie tudo da linha `===== INICIO DO PROMPT =====` até o fim.
3. Na mesma mensagem, cole embaixo o conteúdo inteiro do `resume.tex` (e o questionário preenchido, se fez).
4. Envie e **responda as perguntas**. A IA vai pedir as vagas que você quer, e depois te entrevistar em blocos de até 5 perguntas, cavando números e detalhes. Quanto mais específico você for, melhor o currículo.
5. Ela vai te mostrar um rascunho para aprovar e depois entregar o **`resume.tex` completo** num bloco de código.

> **Dicas:** Seja honesto: tudo que está no currículo pode virar pergunta na entrevista. Não sabe o número exato? Dê uma estimativa ("uns 200 clientes"). Se a conversa ficar longa e a IA começar a esquecer coisas, peça: "me mande o resume.tex completo atual", abra um chat novo e recomece colando o PROMPT + esse arquivo.

---

## Passo 4: Gere o PDF

Abra o `resume.tex` num editor de texto (Bloco de Notas, VS Code), apague tudo, cole o que a IA gerou, salve e rode:
```powershell
powershell -ExecutionPolicy Bypass -File scripts\build.ps1     # Windows
```
```bash
bash scripts/build.sh                                         # macOS / Linux
```
O PDF sai como `resume.pdf` na pasta do repositório.

Deu erro de compilação? Copie a mensagem e cole na IA: "deu este erro, me devolva o resume.tex completo corrigido".

---

## Passo 5: Chegue a 100/100 na checagem técnica

O build mostra algo assim:

```
  OK   15/15  Texto extraivel (nao e imagem)
  OK   10/10  No maximo 2 paginas
  OK   15/15  Sem caracteres que quebram ATS
  OK   20/20  Palavras inteiras (nada partido ou colado)
  OK   15/15  Contato: email, telefone internacional, LinkedIn
  OK   15/15  Secoes padrao (Summary, Skills, Experience, Education)
  OK   10/10  Sem placeholders sobrando (<<...>>)
  NOTA TECNICA: 100/100
```

Não deu 100? Copie a saída inteira, cole na IA e peça o `resume.tex` corrigido. Repita até dar 100.

Aviso `Overfull \hbox` de poucos pt na compilação é normal, pode ignorar. Qualquer outro erro, mande para a IA.

---

## Passo 6: Adapte para cada vaga (a nota de "match")

A checagem do Passo 5 garante que **o ATS consegue ler** seu currículo. Mas os checadores online (e os recrutadores) também dão uma nota de **match com a vaga**, que depende das palavras-chave da descrição. Essa parte muda para cada vaga:

1. Peça para a IA fazer a **Etapa 6** do prompt com a descrição da vaga: ela lista as palavras-chave que faltam e quais você realmente tem.
2. Gere o PDF de novo.
3. Teste em um checador online com a descrição da vaga. Os que têm plano grátis: [Jobscan](https://www.jobscan.co), [Resume Worded](https://resumeworded.com), [Enhancv ATS Checker](https://enhancv.com/resources/resume-checker/).
4. Ajuste até ficar bom, **sem colocar o que você não sabe fazer**.

Dica: salve uma cópia do `.tex` para cada tipo de vaga (ex: `resume-backend.tex`, `resume-fullstack.tex`) e compile com `scripts/build.ps1 resume-backend.tex`.

---

## Passo 7: Envie

- Renomeie o PDF para `Nome-Sobrenome-Resume.pdf` (ex: `Ana-Lima-Resume.pdf`). Nunca `curriculo_final_v3.pdf`.
- Envie sempre o **PDF**, nunca o `.tex`.
- Deixe o LinkedIn coerente com o currículo (mesmo cargo, mesmas datas), em inglês.

---

## Caminho B: IA que edita e compila sozinha (Gemini CLI)

O [Gemini CLI](https://github.com/google-gemini/gemini-cli) é grátis com uma conta Google e lê o `GEMINI.md` deste repositório, que manda ele seguir o `AGENTS.md`. Precisa do [Node.js](https://nodejs.org) 20+.

```bash
npm install -g @google/gemini-cli
cd meu-curriculo
gemini
```

E diga: **"Siga o AGENTS.md e monte meu currículo. Já preenchi o QUESTIONARIO.md."** Ele vai te entrevistar, editar o `resume.tex`, compilar e rodar a checagem até dar 100. Também funciona com GitHub Copilot (plano grátis, no VS Code), Cursor, Codex ou Claude Code.

---

## Por que o template é feito assim (regras de ATS)

ATS converte seu PDF em texto puro antes de qualquer coisa. Se a conversão sair errada, você é descartado sem ninguém ler. O template já resolve isso:

| Problema | O que acontece no ATS | Como o template resolve |
|---|---|---|
| Duas colunas, tabelas, caixas de texto | Texto sai embaralhado, misturando colunas | Uma coluna só |
| Ligaduras tipográficas (fi, fl) | "Certifications" vira "Certiﬁcations" (caractere especial), a palavra-chave não bate | Ligaduras desligadas na fonte |
| Kerning (ajuste entre letras) | Alguns leitores partem palavras: "A WS", "F ull Stack" | Kerning desligado |
| Hifenização automática | "develop-ment" vira duas palavras ou "development" colado errado | Hifenização desligada |
| Aspas curvas, travessão, símbolos de matemática | Viram caracteres estranhos ou somem | Regras no prompt + checagem |
| Foto, ícones, gráficos de nível de skill | ATS ignora ou quebra; fora do Brasil, foto é mal vista | Proibidos |
| Títulos criativos ("Minha jornada") | ATS não acha a seção | Títulos padrão: Summary, Experience, Education... |
| Currículo exportado como imagem | Zero texto lido | Tectonic gera PDF com texto real |

Os pontos de "vaga internacional" (sem foto, sem idade, sem CPF, telefone +55, cursos traduzidos para o equivalente) estão no `PROMPT.md`.

**Tamanho do papel:** o template usa `letterpaper` (padrão EUA e Canadá). Para vagas na Europa, troque por `a4paper` na primeira linha do `resume.tex`.

---

## Problemas comuns

- **`tectonic` não é reconhecido como comando**: feche e abra o terminal depois de instalar. Se continuar, rode o instalador de novo.
- **"execução de scripts foi desabilitada"** no Windows: use o comando com `-ExecutionPolicy Bypass`, como está acima.
- **`Fontconfig error: Cannot load default config file`**: é só um aviso no Windows, pode ignorar.
- **Erro `Undefined control sequence`** ou **`Missing $ inserted`**: geralmente um `&`, `%`, `$`, `#` ou `_` sem `\` antes. Cole o erro na IA.
- **Passou de 2 páginas (ou de 1 para júnior)**: peça à IA para cortar os bullets mais fracos e encurtar experiências antigas.
- **A IA mudou o preâmbulo** (o começo do arquivo): peça para ela restaurar o preâmbulo original do template sem mudanças.

---

Licença MIT. Use, copie, adapte e compartilhe à vontade.
