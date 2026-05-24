import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

#Carregar as variáveis de ambiente
load_dotenv()

cliente_gemini = genai.Client()

#Ler as regras do agente (Prompt) do arquivo de texto
arquivo_prompt = open("prompt.txt", "r", encoding="utf-8")
instrucoes_do_agente = arquivo_prompt.read()
arquivo_prompt.close()

#Configurar o comportamento do modelo passando o prompt
configuracoes_do_modelo = types.GenerateContentConfig(
    system_instruction=instrucoes_do_agente
)

#Iniciar o chat com um modelo atualizado e as configurações
chat_do_agente = cliente_gemini.chats.create(
    model="gemini-2.5-flash",
    config=configuracoes_do_modelo
)

print("=====================================================")
print("🤖 CodeTutor iniciado! Digite 'sair' para encerrar.")
print("=====================================================\n")

#O loop do terminal onde a conversa acontece
while True:
    entrada_do_usuario = input("Você: ").strip()
    
    #Condição de parada do loop
    if entrada_do_usuario.lower() == "sair":
        print("Agente: Bons estudos! Até a próxima.")
        break
    
    #Enviar a mensagem para o Gemini
    resposta = chat_do_agente.send_message(entrada_do_usuario)
    
    #Pegar o texto da resposta e mostrar na tela
    texto_da_resposta = resposta.text
    print(f"\nAgente CodeTutor: {texto_da_resposta}\n")
    print("-" * 50)