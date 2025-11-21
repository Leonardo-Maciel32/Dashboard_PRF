# Carregador de imagem real para o dashboard PRF
import streamlit as st
import base64
import os

def load_background_image(image_path="assets/background.jpg"):
    """Carrega a imagem background.jpg real do disco"""
    
    def get_base64_image(path):
        try:
            with open(path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        except Exception as e:
            st.error(f"Erro ao carregar imagem {path}: {e}")
            return None
    
    # Verificar se o arquivo existe
    if os.path.exists(image_path):
        # Carregar a imagem real
        base64_img = get_base64_image(image_path)
        
        if base64_img:
            css = f"""
            <style>
            /* BACKGROUND COM SUA IMAGEM REAL background.jpg */
            .stApp {{
                background: 
                    /* Overlay para legibilidade */
                    linear-gradient(rgba(255, 255, 255, 0.15), rgba(255, 255, 255, 0.25)),
                    /* Sua imagem real do arquivo */
                    url("data:image/jpeg;base64,{base64_img}");
                background-size: cover !important;
                background-position: center !important;  
                background-repeat: no-repeat !important;
                background-attachment: fixed !important;
                min-height: 100vh;
            }}
            
            /* Containers com transparência para ver a imagem */
            .main .block-container {{
                background: rgba(255, 255, 255, 0.9) !important;
                backdrop-filter: blur(8px) !important;
                border-radius: 20px;
                padding: 2rem;
                margin-top: 1rem;
                box-shadow: 0 8px 32px rgba(0, 51, 102, 0.2);
            }}
            
            /* Sidebar com transparência */
            .css-1d391kg {{
                background: rgba(0, 17, 34, 0.9) !important;
                backdrop-filter: blur(15px) !important;
            }}
            </style>
            """
            
            st.success(f"✅ Imagem carregada: {image_path}")
            return css
        else:
            st.error("❌ Falha ao converter imagem para base64")
            return ""
    else:
        st.warning(f"⚠️ Arquivo não encontrado: {image_path}")
        return ""

def get_real_background_css():
    """Função principal para aplicar a imagem real"""
    return load_background_image("assets/background.jpg")