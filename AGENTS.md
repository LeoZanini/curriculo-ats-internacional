# Instruções para agentes de IA (Gemini CLI, Copilot, Cursor, Codex, Claude Code)

Este repositório gera um currículo em inglês, otimizado para ATS, para vagas internacionais.

## Sua tarefa

1. Leia `PROMPT.md` inteiro e siga o processo e TODAS as regras de lá (etapas 1 a 7). Converse com o usuário em português.
2. Se o usuário tiver preenchido `QUESTIONARIO.md`, leia antes de perguntar e só pergunte o que faltar.
3. Use `examples/example-resume.tex` como referência de qualidade e de formato. Nunca copie o conteúdo dele: é uma pessoa fictícia.
4. Edite o arquivo `resume.tex` diretamente (não crie outro), substituindo todos os campos `<<...>>`. Não altere o preâmbulo.
5. Depois de cada edição, compile e rode a checagem:
   - Windows: `powershell -ExecutionPolicy Bypass -File scripts\build.ps1`
   - macOS / Linux: `bash scripts/build.sh`
6. Corrija até a checagem mostrar `NOTA TECNICA: 100/100` e não houver erros de compilação. Aviso `Overfull \hbox` de poucos pt é aceitável.
7. Se `tectonic` não estiver instalado, rode o instalador: `scripts\install.ps1` (Windows) ou `bash scripts/install.sh`.
8. No fim, faça a Etapa 6 do PROMPT (match com a vaga) e diga ao usuário onde está o PDF.

## Nunca

- Inventar números, empresas, cargos, datas, certificações ou tecnologias.
- Usar travessão (—), meia-risca (–), `--` ou `---` no .tex.
- Adicionar foto, ícones, tabelas, colunas, cores ou pacotes LaTeX novos.
