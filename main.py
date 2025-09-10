import os
import requests
from dotenv import load_dotenv
from gemini import mensagemia
from datetime import datetime

# Carregar variáveis do .env
load_dotenv()

# Importando keys da API do GEMINI e OpenWeather
CHAVE_API_KEY = os.getenv("GEMINI_API_KEY")
OPENWEATHER_KEY = os.getenv("OPENWEATHER_KEY")

# Variáveis da API Cloud WhatsApp
WHATSAPP_TOKEN = os.getenv("WHATSAPP_TOKEN")
PHONE_NUMBER_ID = os.getenv("PHONE_NUMBER_ID")
DESTINO = "5511961983134"  # apenas número com DDD, sem prefixo whatsapp:

# Função para mandar mensagem usando API Cloud do WhatsApp
def enviar_mensagem(texto):
    url = f"https://graph.facebook.com/v19.0/{PHONE_NUMBER_ID}/messages"
    headers = {
        "Authorization": f"Bearer {WHATSAPP_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "messaging_product": "whatsapp",
        "to": f"whatsapp:{DESTINO}",  # prefixo adicionado aqui
        "type": "text",
        "text": {"body": texto}
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response_data = response.json()
        if response.status_code == 200:
            print("✅ Mensagem enviada com sucesso!")
        else:
            print(f"❌ Erro ao enviar mensagem. Status code: {response.status_code}")
            print("Detalhes da resposta:", response_data)
    except Exception as e:
        print("❌ Ocorreu um erro ao tentar enviar a mensagem:", str(e))

# Classificação da velocidade do vento
def classificar_vento(velocidade):
    if velocidade < 3:
        return "vento fraco"
    elif velocidade < 6:
        return "vento moderado"
    elif velocidade < 11:
        return "vento forte"
    elif velocidade < 20:
        return "vento muito forte"
    else:
        return "vendaval/alerta"

# Menu do usuário
def menu():
    print("==== MENU ====")
    print("1. Temperatura")
    print("2. Descrição das Nuvens")
    print("3. Horário do nascer do sol")
    print("4. Horário do pôr do sol")
    print("5. Velocidade do vento")
    print("6. Sair")

# Função principal
def main():
    cidade = input("Digite sua cidade: ")

    # Pegando dados da API OpenWeather
    url = f"http://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={OPENWEATHER_KEY}&units=metric&lang=pt_br"
    clima = requests.get(url).json()

    # Dados importantes
    temp = clima["main"]["temp"]
    nuvens = clima["weather"][0]["description"]
    sunrise = datetime.fromtimestamp(clima["sys"]["sunrise"]).strftime("%H:%M:%S")
    sunset = datetime.fromtimestamp(clima["sys"]["sunset"]).strftime("%H:%M:%S")
    wind = round(clima["wind"]["speed"], 1)

    # Menu
    menu()
    opc = input("Digite:... ")
    match opc:
        case '1':
            enviar_mensagem(f"Temperatura atual: {temp}ºC")
        case '2':
            enviar_mensagem(f"Descrição das nuvens: {nuvens}")
        case '3':
            enviar_mensagem(f"Horário do nascer do sol: {sunrise}")
        case '4':
            enviar_mensagem(f"Horário do pôr do sol: {sunset}")
        case '5':
            enviar_mensagem(f"Velocidade do vento: {wind} m/s --> {classificar_vento(wind)}")
        case '6':
            enviar_mensagem("Saindo do programa...")
            exit()

    # Perguntar sobre IA
    opcao = input("Deseja utilizar I.A para tirar dúvidas sobre algo? (s/n): ").lower()
    if opcao == "s":
        resposta = mensagemia()
        print("Resposta da IA:\n", resposta)
        enviar_mensagem(f"Resposta da IA: {resposta}")
    else:
        print("Não utilizando I.A")

if __name__ == "__main__":
    main()