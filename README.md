# CodeTutor: Tutor de Programação Competitiva

Este projeto é um agente de inteligência artificial feito para a atividade de ingresso do Grupo de Estudos de IA. O CodeTutor funciona como um mentor de programação que ajuda estudantes iniciantes a resolver problemas de lógica e estruturas de dados de forma didática, sem entregar a resposta de bandeja.

## Como Rodar o Projeto

1. Instale as bibliotecas que o projeto precisa usando o comando abaixo no terminal:
   pip install google-genai python-dotenv

2. Crie um arquivo chamado .env na pasta principal do projeto e coloque a sua chave da API do Gemini assim:
   GEMINI_API_KEY=sua_chave_aqui

3. Inicie o agente rodando o comando:
   python agent.py