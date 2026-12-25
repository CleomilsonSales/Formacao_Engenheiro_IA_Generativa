# Formação Engenheiro de IA Generativa - Udemy

**Repositório de estudos do curso _IA na Prática_**

![Python 3.14](https://img.shields.io/badge/Python-3.14-3776AB?style=flat-square&logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter&logoColor=white)
![Status](https://img.shields.io/badge/Status-Em%20aprendizado-64748B?style=flat-square)

## Sobre

Este repositório acompanha meus estudos na **Formação Engenheiro de IA Generativa 2027: IA na Prática**. A proposta é praticar Python, explorar notebooks interativos e organizar a base de desenvolvimento para os próximos exercícios do curso.

O conteúdo atual é introdutório e inclui exemplos simples de código e um notebook Jupyter. Novos estudos e projetos serão adicionados conforme o curso avançar.

## Tecnologias

| Tecnologia | Uso no projeto |
| --- | --- |
| Python 3.14 | Linguagem dos exemplos e exercícios |
| Jupyter Notebook | Execução interativa de código em arquivos `.ipynb` |
| JupyterLab e ipykernel | Ferramentas e kernel para trabalhar com notebooks |
| Visual Studio Code | Editor, com as extensões Python e Jupyter |
| Git e GitHub | Versionamento e publicação do projeto |
| `venv` | Ambiente virtual para as dependências do projeto |

## Estrutura do repositório

| Caminho | Conteúdo |
| --- | --- |
| `Fundamentos/` | Primeiros exercícios e testes com Python e Jupyter |
| `Fundamentos/index.py` | Exercício introdutório de Python |
| `Fundamentos/test.ipynb` | Notebook de estudos |
| `hello.py` | Exemplo básico com texto e variável |
| `hello2.ipynb` | Notebook para praticar execução de células Python |
| `Guia_Completo_Python.pdf` | Material de apoio aos estudos |
| `leiame.txt` | Notas iniciais de configuração do ambiente |
| `requirements.txt` | Dependências Python do ambiente |
| `.gitignore` | Arquivos e pastas locais ignorados pelo Git |

A pasta `.venv/` é criada localmente para o ambiente virtual e não deve ser enviada ao GitHub.

## Começar

Com Python instalado, abra o PowerShell na pasta do projeto e execute:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Para usar notebooks no VS Code, instale as extensões **Python** e **Jupyter**. Abra um arquivo `.ipynb` e selecione como kernel o Python do ambiente `.venv`.

## Executar

Rode o exemplo Python pelo terminal:

```powershell
python hello.py
```

Nos notebooks, selecione o kernel `.venv` e execute uma célula.

## Objetivo de aprendizado

- Praticar a sintaxe básica de Python
- Aprender a executar e organizar código em notebooks
- Manter um ambiente de desenvolvimento reproduzível
- Construir a base para os próximos projetos do curso
