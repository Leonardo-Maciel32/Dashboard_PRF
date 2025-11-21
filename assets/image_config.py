# Configuração de Imagens para Dashboard PRF
# Instruções para adicionar imagem JPG como fundo

"""
COMO ADICIONAR UMA IMAGEM JPG COMO FUNDO DO DASHBOARD:

1. PREPARAR A IMAGEM:
   - Formato: JPG, JPEG ou PNG
   - Tamanho recomendado: Máximo 2MB para boa performance
   - Resolução: 1920x1080 ou similar (Full HD)
   - Nome sugerido: background.jpg

2. ONDE COLOCAR A IMAGEM:
   Opção A: assets/background.jpg
   Opção B: assets/images/prf_background.jpg
   Opção C: Qualquer local, mas atualize o caminho no código

3. CÓDIGO PARA USAR (já implementado no dashboard):
   - A função get_base64_image() converte a imagem para base64
   - O CSS usa a imagem como background-image
   - Se a imagem não for encontrada, usa os gradientes originais

4. AJUSTES DE OPACIDADE:
   Para controlar a transparência da imagem, modifique:
   linear-gradient(rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.2))
   
   Valores de 0.0 (transparente) a 1.0 (opaco):
   - 0.1 = Imagem muito visível
   - 0.3 = Imagem moderadamente visível  
   - 0.5 = Imagem balanceada
   - 0.7 = Imagem mais sutil

5. PROPRIEDADES CSS APLICADAS:
   - background-size: cover (imagem cobre toda a tela)
   - background-position: center (centralizada)
   - background-attachment: fixed (fixada durante scroll)
   - background-repeat: no-repeat (não repete)

6. EXEMPLO DE USO ALTERNATIVO NO SIDEBAR:
"""

import base64
import os

def setup_background_image(image_path="assets/background.jpg", opacity=0.2):
    """
    Configurar imagem de fundo para o dashboard
    
    Args:
        image_path (str): Caminho para a imagem
        opacity (float): Opacidade do overlay (0.0 a 1.0)
    
    Returns:
        str: CSS para aplicar no Streamlit
    """
    
    def get_base64_image(path):
        try:
            with open(path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        except Exception as e:
            print(f"Erro ao carregar imagem {path}: {e}")
            return None
    
    if os.path.exists(image_path):
        base64_img = get_base64_image(image_path)
        if base64_img:
            return f"""
            <style>
            .stApp {{
                background: 
                    linear-gradient(rgba(255, 255, 255, {opacity}), rgba(255, 255, 255, {opacity})),
                    url("data:image/jpeg;base64,{base64_img}");
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
                min-height: 100vh;
            }}
            
            /* Melhorar legibilidade dos containers */
            .main .block-container {{
                background: rgba(255, 255, 255, 0.95);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                padding: 2rem;
                margin-top: 1rem;
                box-shadow: 0 8px 32px rgba(0, 51, 102, 0.15);
            }}
            </style>
            """
    
    return ""  # Retorna vazio se imagem não encontrada

# Exemplo de diferentes configurações
BACKGROUND_CONFIGS = {
    "subtle": {"opacity": 0.1, "blur": "blur(5px)"},
    "medium": {"opacity": 0.3, "blur": "blur(10px)"},
    "strong": {"opacity": 0.5, "blur": "blur(15px)"}
}

def get_background_css_with_config(image_path, config="medium"):
    """Usar configuração pré-definida"""
    cfg = BACKGROUND_CONFIGS.get(config, BACKGROUND_CONFIGS["medium"])
    return setup_background_image(image_path, cfg["opacity"])