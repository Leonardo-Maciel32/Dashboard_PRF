import base64
import streamlit as st
from pathlib import Path

def get_base64_of_image(image_path):
    """
    Converte uma imagem para string base64
    """
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception as e:
        st.error(f"Erro ao carregar imagem: {e}")
        return None

def create_background_css(image_path, opacity=0.3):
    """
    Cria CSS para usar imagem como fundo
    
    Args:
        image_path (str): Caminho para a imagem
        opacity (float): Opacidade da imagem (0.0 a 1.0)
    
    Returns:
        str: CSS para aplicar como fundo
    """
    base64_img = get_base64_of_image(image_path)
    
    if not base64_img:
        return ""
    
    css = f"""
    <style>
    /* Background principal com imagem PRF */
    .stApp {{
        background: 
            /* Sua imagem PRF com opacidade controlada */
            linear-gradient(rgba(255, 255, 255, {1-opacity}), rgba(255, 255, 255, {1-opacity})),
            url("data:image/jpeg;base64,{base64_img}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    
    /* Opcional: Ajustar containers para melhor legibilidade */
    .main .block-container {{
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1rem;
        box-shadow: 0 8px 32px rgba(0, 51, 102, 0.15);
        border: 1px solid rgba(0, 102, 204, 0.1);
    }}
    </style>
    """
    
    return css

def create_sidebar_background_css(image_path, opacity=0.2):
    """
    Cria CSS para usar imagem no sidebar
    """
    base64_img = get_base64_of_image(image_path)
    
    if not base64_img:
        return ""
    
    css = f"""
    <style>
    /* Background do sidebar com imagem */
    .css-1d391kg {{
        background: 
            linear-gradient(rgba(0, 17, 34, 0.9), rgba(0, 51, 102, 0.8)),
            url("data:image/jpeg;base64,{base64_img}");
        background-size: cover;
        background-position: center;
        backdrop-filter: blur(20px);
    }}
    </style>
    """
    
    return css