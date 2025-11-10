import os
from dotenv import load_dotenv
from src.screen_capture import ScreenCapture
from src.ocr_handler import OCRHandler
from src.gpt_analyzer import GPTAnalyzer

def main():
    # Carrega variáveis de ambiente
    load_dotenv()
    
    # Inicializa componentes
    screen_capture = ScreenCapture()
    ocr_handler = OCRHandler()
    gpt_analyzer = GPTAnalyzer(api_key=os.getenv('OPENAI_API_KEY'))
    
    try:
        while True:
            # Captura tela
            image = screen_capture.capture()
            
            # Extrai texto
            text = ocr_handler.extract_text(image)
            
            # Analisa com GPT
            analysis = gpt_analyzer.analyze(text)
            
            # Exibe resultado
            print("\nAnálise GPT:", analysis)
            
            # Aguarda próxima iteração
            time.sleep(5)
            
    except KeyboardInterrupt:
        print("\nPrograma encerrado pelo usuário")
    except Exception as e:
        print(f"Erro: {str(e)}")

if __name__ == "__main__":
    main()