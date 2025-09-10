import os
import google.generativeai as genai
from dotenv import load_dotenv

#Carregando variaveis de ambiente do arquivo .env
load_dotenv()

#Obtém a chave da API Gemini com o ambiente
CHAVE_API_KEY = os.getenv("GEMINI_API_KEY")

#Configura a biblioteca Gemini com a chave da API
genai.configure(api_key=CHAVE_API_KEY)

#Define o modelo Gemini a ser utilizado
MODELO_ESCOLHIDO = "gemini-1.5-flash"

#Instruções do sistema ara orientar o modelo na geração de conteudo
def mensagemia():
    prompt_sistema = input("Digite a instrução do sistema para a I.A:... ")

    llm = genai.GenerativeModel(
        model_name=MODELO_ESCOLHIDO,
        system_instruction=prompt_sistema,
        generation_config={
            "max_output_tokens": 500
        }
    )

    pergunta = input("Digite o prompt aqui:... ")
    resposta = llm.generate_content(pergunta)

    return resposta.text