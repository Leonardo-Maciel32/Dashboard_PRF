# Arquivo para aplicar imagem de fundo personalizada
# Este arquivo será importado no dashboard principal

import streamlit as st

def apply_custom_background():
    """Aplica a imagem de fundo personalizada do usuário"""
    
    # SUA IMAGEM COMPLETA EM BASE64
    user_image_base64 = "/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBD/wAARCgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBD/xAARAEAAgEDAwIEAwUFBAQAAAF9AQIDAAQRBRIhMQVBE1FhByJxFDKBkaEII0KxwRVS0fAkM2JyggkKFhcYGRolJicoKSo0NTY3ODk6Q0RFRkdISUpTVFVWV1hZWmNkZWZnaGlqc3R1dnd4eXqDhIWGh4iJipKTlJWWl5iZmqKjpKWmp6ipqrKztLW2t7i5usLDxMXGx8jJytLT1NXW19jZ2uHi4+Tl5ufo6erx8vP09fb3+Pn6/8QAHwEAAQUBAQEBAQEBAAAAAAAAAAABAgMEBSExBhJBUQdhcQITMoEIFEKRobHBCSMzUvAVYnLRChYkNOEl8RcYGRomJygpKjU2Nzg5OkNERUZHSElKU1RVVldYWVpjZGVmZ2hpanN0dXZ3eHl6goOEhYaHiImKkpOUlZaXmJmaoqOkpaanqKmqsrO0tba3uLm6wsPExcbHyMnK0tPU1dbX2Nna4uPk5ebn6Onq8vP09fb3+Pn6/9oADAMBAAIRAxEAPwD/2wBDAAMCAgICAgMCAgIDAwMDBAYEBAQEBAgGBgUGCQgKCgkICQkKDA8MCgsOCwkJDRENDg8QEBEQCgwSExIQEw8QEBD/2wBDAQMDAwQDBAgEBAgQCwkLEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBD/wAARC"
    
    # CSS personalizado com sua imagem
    custom_css = f"""
    <style>
    /* OVERRIDE: Background personalizado com sua imagem PRF */
    .stApp {{
        background: 
            /* Overlay semi-transparente para legibilidade */
            linear-gradient(rgba(255, 255, 255, 0.2), rgba(255, 255, 255, 0.3)),
            /* Sua imagem PRF */
            url("data:image/jpeg;base64,{user_image_base64}");
        background-size: cover !important;
        background-position: center !important;
        background-repeat: no-repeat !important;
        background-attachment: fixed !important;
        min-height: 100vh;
    }}
    
    /* Melhorar legibilidade dos containers */
    .main .block-container {{
        background: rgba(255, 255, 255, 0.92) !important;
        backdrop-filter: blur(12px) !important;
        border-radius: 20px;
        padding: 2rem;
        margin-top: 1rem;
        box-shadow: 0 8px 32px rgba(0, 51, 102, 0.2);
        border: 1px solid rgba(0, 102, 204, 0.15);
    }}
    
    /* Sidebar com efeito da imagem */
    .css-1d391kg {{
        background: 
            linear-gradient(180deg, 
                rgba(0, 17, 34, 0.95) 0%, 
                rgba(0, 51, 102, 0.9) 50%, 
                rgba(0, 102, 204, 0.85) 100%
            ) !important;
        backdrop-filter: blur(20px);
        border-radius: 0 20px 20px 0;
        border-right: 4px solid rgba(255, 204, 0, 0.9);
    }}
    
    /* Headers com melhor contraste */
    .main-header {{
        background: 
            linear-gradient(135deg, 
                rgba(0, 17, 34, 0.92) 0%, 
                rgba(0, 51, 102, 0.88) 50%, 
                rgba(0, 102, 204, 0.85) 100%
            ) !important;
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 2.5rem;
        margin-bottom: 2rem;
        box-shadow: 0 12px 40px rgba(0, 51, 102, 0.4);
        border: 2px solid rgba(255, 204, 0, 0.4);
    }}
    
    /* Cards de métricas com transparência */
    .metric-container {{
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(10px);
        border-radius: 18px;
        padding: 1.5rem;
        margin: 0.8rem 0;
        box-shadow: 0 6px 20px rgba(0, 51, 102, 0.15);
        border: 2px solid rgba(0, 102, 204, 0.2);
    }}
    
    /* Gráficos com fundo semi-transparente */
    .element-container:has(.stPlotlyChart) {{
        background: rgba(255, 255, 255, 0.95) !important;
        backdrop-filter: blur(8px);
        border-radius: 18px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 0 6px 20px rgba(0, 51, 102, 0.12);
        border: 1px solid rgba(255, 140, 0, 0.1);
    }}
    </style>
    """
    
    return custom_css