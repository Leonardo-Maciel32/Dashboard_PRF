# PRF Background - Versão Limpa
# Imagem personalizada para o dashboard PRF

import streamlit as st

def get_prf_background_css():
    """Aplica sua imagem PRF como fundo do dashboard"""
    
    css = """
    <style>
    /* BACKGROUND PRF PERSONALIZADO - VERSÃO LIMPA */
    .stApp {
        background: 
            linear-gradient(rgba(255, 255, 255, 0.2), rgba(255, 255, 255, 0.3)),
            url("data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/2wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBD/wAARCAJnBAADASIAAhEBAxEB");
        background-size: cover !important;
        background-position: center !important;  
        background-repeat: no-repeat !important;
        background-attachment: fixed !important;
    }
    
    /* Containers semi-transparentes */
    .main .block-container {
        background: rgba(255, 255, 255, 0.9) !important;
        backdrop-filter: blur(8px) !important;
    }
    </style>
    """
    
    return css