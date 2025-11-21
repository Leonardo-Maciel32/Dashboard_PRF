import numpy as np
import streamlit as st
import pandas as pd
import sqlalchemy
import urllib.parse
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from typing import Dict
import os
import base64
import textwrap

###########################################################
# CONFIGURAÇÃO INICIAL E ESTILO DA PÁGINA
# Define título, layout, ícone e estado inicial do sidebar
###########################################################
# Configurar página
st.set_page_config(
    page_title="Dashboard TCC - Acidentes PRF",
    page_icon=" ",
    layout="wide",
    initial_sidebar_state="expanded"
)

###########################################################
# FUNÇÃO PARA CARREGAR IMAGEM DE FUNDO (background.jpg)
# Retorna CSS para aplicar imagem real como fundo do dashboard
###########################################################
# CARREGAR IMAGEM REAL background.jpg

# Função para carregar background.jpg
def load_real_background():
    image_path = "assets/background.jpg"
    if os.path.exists(image_path):
        try:
            with open(image_path, "rb") as img_file:
                base64_img = base64.b64encode(img_file.read()).decode()
            
            css = f"""
            <style>
            .stApp {{
                background: 
                        linear-gradient(rgba(255, 255, 255, 0.15), rgba(255, 255, 255, 0.25)),
                        url("data:image/jpeg;base64,{base64_img}");
                    background-size: cover !important;
                background-position: center !important;  
                background-repeat: no-repeat !important;
                background-attachment: fixed !important;
            }}
            
            .main .block-container {{
                background: rgba(255, 255, 255, 0.9) !important;
                backdrop-filter: blur(8px) !important;
            }}
            </style>
            """
            return css
        except Exception:
            return ""
    return ""

###########################################################
# APLICAÇÃO DO CSS DE FUNDO NA PÁGINA
###########################################################
# Aplicar a imagem
background_css = load_real_background()
if background_css:
    st.markdown(background_css, unsafe_allow_html=True)

###########################################################
# FUNÇÃO UTILITÁRIA: CONVERTE IMAGEM PARA BASE64
# Usada para exibir imagens inline no HTML/CSS
###########################################################
# Função para carregar imagem como base64
def get_base64_image(image_path):
    """Converte imagem para base64"""
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception:
        return None

###########################################################
# CSS PERSONALIZADO INTEGRADO
# Estilização visual do dashboard, inspirado na PRF e rodovias
###########################################################
# CSS PERSONALIZADO INTEGRADO - Baseado no style.css
# CSS para uniformizar tabela (fundo azul, borda amarela)
st.markdown(
    """
    <style>
    /* Seleciona a tabela do Streamlit */
    .stDataFrame, .stTable {
        background-color: #003366 !important; /* azul escuro igual aos gráficos */
        border: 3px solid #FFD700 !important; /* borda amarela padrão */
        border-radius: 8px !important;
        color: white !important;
    }
    /* Header da tabela */
    .stDataFrame thead tr th, .stTable thead tr th {
        background-color: #003366 !important;
        color: #FFD700 !important;
        border-bottom: 2px solid #FFD700 !important;
    }
    /* Linhas da tabela */
    .stDataFrame tbody tr, .stTable tbody tr {
        background-color: #003366 !important;
        border-bottom: 1px solid #FFD700 !important;
    }
    /* Células da tabela */
    .stDataFrame td, .stTable td {
        background-color: #003366 !important;
        color: white !important;
        border: 1px solid #FFD700 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.markdown("""
<style>
    /* =====================================================
       VARIÁVEIS CSS PARA FÁCIL PERSONALIZAÇÃO
       ===================================================== 
       Essas variáveis definem as cores principais do tema.
       Mude aqui para alterar todas as cores do dashboard!
    */
    :root {
        --primary-color: #003366;    /* 🔵 Azul escuro principal da PRF */
        --secondary-color: #0066cc;  /* 🔵 Azul médio para botões e links */
        --accent-color: #FFD700;     /* 🟡 Dourado oficial da PRF (emblemas) */
        --danger-color: #cc0000;     /* 🔴 Vermelho para mortes e alertas */
        --success-color: #009900;    /* 🟢 Verde para sucessos e ilesos */
        --text-color: #333333;       /* ⚫ Cor padrão do texto */
        --bg-overlay: rgba(255, 255, 255, 0.95); /* ⚪ Fundo branco translúcido */
    }

    /* =====================================================
       HEADER/TOOLBAR STREAMLIT TRANSPARENTE
       ===================================================== 
       Remove ou deixa transparente o header padrão do Streamlit
    */
    header[data-testid="stHeader"] {
        background: transparent !important;
        border-bottom: none !important;
    }
    
    .stAppHeader {
        background: transparent !important;
    }
    
    /* Para versões mais antigas do Streamlit */
    .css-18e3th9, .css-1d391kg {
        background: transparent !important;
    }

    /* =====================================================
       BACKGROUND PRINCIPAL DO DASHBOARD
       ===================================================== 
       Controla a aparência da área principal onde ficam 
       os gráficos e métricas
    */
    .main .block-container {
        background: var(--bg-overlay) !important;              /* Fundo branco translúcido */
        backdrop-filter: blur(20px) !important;                /* Efeito de desfoque no fundo */
        border-radius: 25px !important;                        /* Bordas arredondadas */
        padding: 2.5rem !important;                            /* Espaçamento interno */
        margin: 1rem !important;                               /* Margem externa */
        box-shadow:                                            /* Sombras múltiplas para profundidade */
            0 15px 45px rgba(0, 51, 102, 0.2),                /* Sombra principal azulada */
            inset 0 2px 0 rgba(255, 255, 255, 0.9),           /* Brilho interno no topo */
            0 0 0 1px rgba(0, 102, 204, 0.1) !important;      /* Borda sutil azul */
        border: 2px solid rgba(255, 204, 0, 0.3) !important;  /* Borda dourada da PRF */
        position: relative;                                     /* Para elementos posicionados */
    }
    
    /* =====================================================
       EFEITOS VISUAIS INSPIRADOS NA RODOVIA
       ===================================================== 
       Cria uma camada de efeitos que simula o ambiente
       rodoviário sobre a imagem de fundo
    */
    .stApp::before {
        content: '';                    /* Elemento vazio para efeitos */
        position: fixed;                /* Fica fixo na tela */
        top: 0;                        /* Ocupa toda a tela */
        left: 0;
        right: 0;
        bottom: 0;
        background:                     /* Múltiplos gradientes sobrepostos */
            /*  Simula a perspectiva da rodovia */
            linear-gradient(
                170deg,                                         /* Ângulo diagonal */
                transparent 0%,                                 /* Começa transparente */
                transparent 70%,                                /* Mantém transparente até 70% */
                rgba(105, 105, 105, 0.1) 75%,                 /* Cinza claro (asfalto) */
                rgba(169, 169, 169, 0.15) 85%,                /* Cinza médio */
                rgba(192, 192, 192, 0.2) 95%,                 /* Cinza mais forte */
                rgba(220, 220, 220, 0.25) 100%                /* Cinza claro no final */
            ),
            /*  Linhas divisórias amarelas da pista */
            repeating-linear-gradient(
                180deg,                                         /* Vertical */
                transparent 0%,                                 /* Espaço transparente */
                transparent 85%,                                /* Continua transparente */
                rgba(255, 255, 0, 0.1) 87%,                   /* Linha amarela sutil */
                rgba(255, 255, 0, 0.1) 89%,                   /* Continua a linha */
                transparent 91%,                                /* Volta ao transparente */
                transparent 100%                                /* Termina transparente */
            );
        pointer-events: none;           /* Não interfere nos cliques */
        z-index: -1;                   /* Fica atrás de tudo */
    }
    
    /* =====================================================
       EMBLEMA FLUTUANTE DA PRF
       ===================================================== 
       Cria o badge oficial da PRF no canto superior direito
       com animação sutil de pulsação
    */
    .stApp::after {
        content: 'PRF';         /* Texto do emblema */
        position: fixed;                                      /* Fica fixo no canto */
        top:60px;                                           /* 50px do topo */
        right: 20px;                                         /* 20px da direita */
        background:                                          /* Fundo com gradiente PRF */
            linear-gradient(135deg, 
                var(--primary-color) 0%,                     /* Azul escuro no início */
                var(--secondary-color) 100%                  /* Azul claro no final */
            );
        color: var(--accent-color);                          /* Texto dourado */
        padding: 0.8rem 1.5rem;                             /* Espaçamento interno */
        border-radius: 25px;                                 /* Bordas bem arredondadas */
        font-weight: bold;                                   /* Texto em negrito */
        font-size: 0.9rem;                                  /* Tamanho da fonte */
        border: 3px solid var(--accent-color);               /* Borda dourada */
        text-shadow: 2px 2px 4px rgba(0,0,0,0.8);          /* Sombra no texto */
        box-shadow:                                          /* Múltiplas sombras */
            0 8px 25px rgba(0,0,0,0.4),                     /* Sombra externa escura */
            inset 0 1px 0 rgba(255,255,255,0.2);            /* Brilho interno sutil */
        z-index: 1000;                                       /* Sempre no topo */
        pointer-events: none;                                /* Não interfere nos cliques */
        opacity: 0.95;                                       /* Levemente transparente */
        animation: pulse 3s ease-in-out infinite;            /* Animação de pulsação */
    }
    
    /* =====================================================
       ANIMAÇÃO DE PULSAÇÃO DO EMBLEMA
       ===================================================== 
       Define o efeito de respiração do emblema PRF
    */
    @keyframes pulse {
        0%, 100% {                                           /* No início e fim */
            opacity: 0.95;                                   /* Opacidade normal */
            transform: scale(1);                             /* Tamanho normal */
        }
        50% {                                               /* No meio da animação */
            opacity: 1;                                      /* Totalmente opaco */
            transform: scale(1.02);                          /* Ligeiramente maior */
        }
    }
    
    /* =====================================================
       SIDEBAR - INSPIRADO NO UNIFORME DA PRF
       ===================================================== 
       Estiliza a barra lateral esquerda com as cores
       oficiais da PRF e texturas do uniforme
    */
    .css-1d391kg {
        background:                                          /* Fundo com múltiplas camadas */
            linear-gradient(180deg,                          /* Gradiente vertical */
                rgba(0, 17, 34, 0.96) 0%,                  /* Azul muito escuro no topo */
                rgba(0, 51, 102, 0.94) 50%,                /* Azul PRF no meio */
                rgba(0, 102, 204, 0.92) 100%               /* Azul mais claro embaixo */
            ),
            /*  Textura sutil que simula o tecido do uniforme */
            repeating-linear-gradient(
                45deg,                                       /* Diagonal */
                transparent,                                 /* Espaço transparente */
                transparent 2px,                             /* Continua por 2px */
                rgba(255, 255, 255, 0.01) 2px,             /* Linha branca quase invisível */
                rgba(255, 255, 255, 0.01) 4px              /* Continua por mais 2px */
            );
        backdrop-filter: blur(20px);                         /* Desfoque do fundo */
        border-radius: 0 20px 20px 0;                       /* Bordas arredondadas só na direita */
        border-right: 4px solid rgba(255, 204, 0, 0.9);     /* Borda dourada da PRF */
        box-shadow:                                          /* Sombras para profundidade */
            inset -2px 0 10px rgba(0, 0, 0, 0.3),          /* Sombra interna */
            2px 0 20px rgba(0, 51, 102, 0.4);              /* Sombra externa azulada */
        position: relative;                                  /* Para elementos filhos posicionados */
    }
    
    /* Adicionar um efeito de borda dourada como no uniforme */
    .css-1d391kg::before {
        content: '';
        position: absolute;
        top: 20px;
        right: -2px;
        bottom: 20px;
        width: 2px;
        background: linear-gradient(180deg, 
            transparent 0%,
            rgba(255, 215, 0, 0.8) 20%,
            rgba(255, 215, 0, 1) 50%,
            rgba(255, 215, 0, 0.8) 80%,
            transparent 100%
        );
        border-radius: 1px;
    }
    
    /* Títulos */
    .css-1d391kg h1, .css-1d391kg h2, .css-1d391kg h3 {
        color: white !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
    }
    
    /* Labels do sidebar */
    .css-1d391kg .stSelectbox label, 
    .css-1d391kg .stMultiSelect label,
    .css-1d391kg .stDateInput label {
        color: white !important;
        font-weight: bold;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
    }
    
    /* =====================================================
       MÉTRICAS (KPIS) - INSPIRADAS EM EQUIPAMENTOS RODOVIÁRIOS
       ===================================================== 
       Estiliza os cartões de métricas (acidentes, mortos, etc.)
       com padrões que lembram sinalização de trânsito
    */
    .metric-container {
        background:                                          /* Fundo com múltiplas camadas */
            linear-gradient(135deg,                          /* Gradiente diagonal */
                rgba(255, 255, 255, 0.95) 0%,              /* Branco quase opaco no início */
                rgba(240, 248, 255, 0.9) 100%              /* Azul muito claro no final */
            ),
            linear-gradient(45deg,                           /* Diagonal para criar listras */
                transparent 25%,                             /* Espaço transparente */
                rgba(255, 140, 0, 0.02) 25%,               /* Laranja muito sutil */
                rgba(255, 140, 0, 0.02) 50%,               /* Continua o laranja */
                transparent 50%                              /* Volta ao transparente */
            );
        border-radius: 18px;                                 /* Bordas bem arredondadas */
        padding: 1.5rem;                                     /* Espaçamento interno generoso */
        margin: 0.8rem 0;                                    /* Margem vertical */
        box-shadow:                                          /* Múltiplas sombras para profundidade */
            0 6px 20px rgba(0, 51, 102, 0.15),             /* Sombra principal azulada */
            0 2px 8px rgba(0, 0, 0, 0.1),                  /* Sombra secundária preta */
            inset 0 1px 0 rgba(255, 255, 255, 0.8);        /* Brilho interno no topo */
        border: 2px solid rgba(0, 102, 204, 0.2);           /* Borda azul sutil */
        backdrop-filter: blur(15px);                         /* Desfoque do fundo */
        position: relative;                                  /* Para elementos posicionados */
        transition: all 0.3s ease;                          /* Transição suave para hover */
    }
    
    .metric-container::before {
        content: '';
        position: absolute;
        top: 8px;
        right: 8px;
        width: 6px;
        height: 6px;
        background: rgba(255, 140, 0, 0.6);
        border-radius: 50%;
        box-shadow: 0 0 8px rgba(255, 140, 0, 0.4);
    }
    
    .metric-container:hover {
        transform: translateY(-3px);
        box-shadow: 
            0 10px 30px rgba(0, 51, 102, 0.25),
            0 4px 12px rgba(0, 0, 0, 0.15),
            inset 0 1px 0 rgba(255, 255, 255, 0.9);
    }
    
    /* Header principal - inspirado na imagem PRF rodovia */
    .main-header {
        background: transparent;
        width: 100%;
        height: 25vh;
        border-radius: 20px;
        padding: 0.5rem;
        margin-bottom: 2rem;
        text-align: center;
        box-shadow: 
            0 12px 40px rgba(0, 51, 102, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(1px);
        border: 2px solid rgba(255, 204, 0, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        right: -50%;
        bottom: -50%;
        background: 
            /* Simular reflexos de luz na pista */
            radial-gradient(ellipse at 30% 70%, rgba(255, 255, 255, 0.03) 0%, transparent 70%),
            radial-gradient(ellipse at 70% 30%, rgba(255, 255, 255, 0.02) 0%, transparent 60%);
        border-radius: 20px;
        opacity: 0.6;
        animation: subtle-shine 8s ease-in-out infinite alternate;
    }
    
    @keyframes subtle-shine {
        0% { transform: translateX(-10px) translateY(-10px); }
        100% { transform: translateX(10px) translateY(10px); }
    }
    
    .main-header h1 {
        color: white !important;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.7);
        font-size: 2.5rem !important;
    }
    
    .main-header p {
        color: rgba(255, 255, 255, 0.9) !important;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
        font-size: 1.2rem;
    }
    
    /* Botões */
    .stButton > button {
        background: linear-gradient(135deg, #003366 0%, #0066cc 100%);
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: bold;
        text-shadow: 1px 1px 2px rgba(0,0,0,0.5);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #0066cc 0%, #003366 100%);
        box-shadow: 0 4px 16px rgba(0, 102, 204, 0.4);
        transform: translateY(-2px);
    }
    
    /* Cards de informação */
    .info-card {
        background: linear-gradient(135deg, rgba(0, 102, 204, 0.1) 0%, rgba(255, 255, 255, 0.8) 100%);
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 5px solid #0066cc;
        backdrop-filter: blur(10px);
        box-shadow: 0 4px 16px rgba(0, 51, 102, 0.1);
    }
    
    /* Ajustes para gráficos - ambiente rodoviário */
    .element-container:has(.stPlotlyChart) {
        background: 
            rgba(255, 255, 255, 0.95),
            /* Padrão sutil que lembra o asfalto */
            repeating-linear-gradient(
                0deg,
                transparent,
                transparent 48px,
                rgba(0, 51, 102, 0.01) 50px
            );
        border-radius: 18px;
        padding: 1.5rem;
        margin: 1.5rem 0;
        box-shadow: 
            0 6px 20px rgba(0, 51, 102, 0.12),
            0 2px 8px rgba(0, 0, 0, 0.08),
            inset 0 1px 0 rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 140, 0, 0.1);
        position: relative;
    }
    
    /* Adicionar elementos decorativos que lembram cones de trânsito */
    .stColumns > div:first-child .element-container::before {
        content: '';
        position: absolute;
        top: -8px;
        left: 15px;
        font-size: 0.8rem;
        opacity: 0.6;
        color: #FF8C00;
    }
    
    .stColumns > div:last-child .element-container::before {
        content: '';
        position: absolute;
        top: -8px;
        right: 15px;
        font-size: 0.8rem;
        opacity: 0.6;
        color: #FF8C00;
    }
    
    /* Efeito de pista com reflexo sutil inspirado na imagem PRF */
    .main .block-container::after {
        content: '';
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        height: 120px;
        background: 
            /* Simular o asfalto da rodovia da imagem */
            linear-gradient(0deg, 
                rgba(105, 105, 105, 0.2) 0%, 
                rgba(128, 128, 128, 0.15) 30%,
                rgba(169, 169, 169, 0.1) 60%, 
                transparent 100%
            ),
            /* Adicionar reflexos sutis como na pista molhada */
            repeating-linear-gradient(
                90deg,
                transparent 0%,
                transparent 48px,
                rgba(255, 255, 255, 0.02) 50px,
                rgba(255, 255, 255, 0.02) 52px
            );
        pointer-events: none;
        z-index: -1;
    }
    
    /* Elementos decorativos inspirados na imagem PRF - Cones de trânsito */
    .stColumns > div:nth-child(1)::before {
        content: '';
        position: fixed;
        bottom: 20px;
        left: 5%;
        font-size: 1.5rem;
        opacity: 0.3;
        z-index: 0;
        animation: pulse-cone 3s ease-in-out infinite;
    }
    
    .stColumns > div:nth-child(2)::before {
        content: '';
        position: fixed;
        bottom: 40px;
        right: 8%;
        font-size: 1.2rem;
        opacity: 0.4;
        color: #FF4500;
        z-index: 0;
        animation: pulse-cone 2.5s ease-in-out infinite 0.5s;
    }
    
    .stColumns > div:last-child::after {
        content: '';
        position: fixed;
        bottom: 60px;
        right: 15%;
        font-size: 1rem;
        opacity: 0.3;
        z-index: 0;
        animation: pulse-cone 4s ease-in-out infinite 1s;
    }
    
    @keyframes pulse-cone {
        0%, 100% { 
            opacity: 0.2;
            transform: scale(1);
        }
        50% { 
            opacity: 0.5;
            transform: scale(1.1);
        }
    }
    
    /* Elemento visual do uniforme PRF no canto */
    .element-container:has(.stPlotlyChart):nth-child(odd)::before {
        content: '';
        position: absolute;
        top: -15px;
        right: -10px;
        font-size: 1.2rem;
        opacity: 0.15;
        z-index: 1;
    }
    
    /* Simular barreira de segurança da rodovia */
    .stMarkdown:first-of-type::after {
        content: '';
        position: fixed;
        top: 50%;
        left: -50px;
        width: 100px;
        height: 4px;
        background: repeating-linear-gradient(
            90deg,
            rgba(255, 255, 255, 0.1) 0%,
            rgba(255, 255, 255, 0.1) 10px,
            rgba(220, 220, 220, 0.08) 10px,
            rgba(220, 220, 220, 0.08) 20px
        );
        transform: rotate(45deg);
        opacity: 0.3;
        z-index: -1;
    }
    
    /* =====================================================
       ESTILOS DINÂMICOS PARA MÉTRICAS
       ===================================================== 
       Define animações e efeitos de hover para os cartões de métricas
    */
    .metric {
        transition: all 0.3s ease !important;               /* Transição suave de 0.3 segundos */
        border-radius: 15px !important;                     /* Bordas arredondadas */
        padding: 1.5rem !important;                         /* Espaçamento interno */
        background: linear-gradient(135deg,                  /* Fundo com gradiente */
            rgba(255, 255, 255, 0.95) 0%,                  /* Branco no início */
            rgba(248, 249, 250, 0.9) 100%) !important;     /* Cinza muito claro no final */
        border: 2px solid transparent !important;           /* Borda transparente inicial */
        box-shadow: 0 4px 15px rgba(0, 51, 102, 0.1) !important; /* Sombra sutil azulada */
    }
    
    /* 🖱️ Efeito quando o mouse passa sobre a métrica */
    .metric:hover {
        transform: translateY(-5px) scale(1.02) !important; /* Move para cima e aumenta levemente */
        box-shadow: 0 12px 30px rgba(0, 51, 102, 0.2) !important; /* Sombra mais intensa */
        border-color: var(--accent-color) !important;       /* Borda dourada aparece */
    }
    
    /* =====================================================
       MÉTRICAS COM CORES ESPECÍFICAS POR TIPO
       ===================================================== 
       Cada métrica tem sua cor baseada no significado:
       1ª = Azul (Total), 2ª = Vermelho (Mortes), etc.
    */
    /* 📊 1ª Métrica: Total de Acidentes (Azul) */
    [data-testid="metric-container"]:nth-child(1) {
        background: linear-gradient(135deg, #e3f2fd 0%, #1976d2 100%) !important; /* Azul claro → escuro */
        color: white !important;                             /* Texto branco */
    }
    
    /* ☠️ 2ª Métrica: Mortes (Vermelho) */
    [data-testid="metric-container"]:nth-child(2) {
        background: linear-gradient(135deg, #ffebee 0%, #d32f2f 100%) !important; /* Rosa claro → vermelho */
        color: white !important;                             /* Texto branco */
    }
    
    /* 🏥 3ª Métrica: Feridos (Laranja) */
    [data-testid="metric-container"]:nth-child(3) {
        background: linear-gradient(135deg, #fff3e0 0%, #f57c00 100%) !important; /* Bege → laranja */
        color: white !important;                             /* Texto branco */
    }
    
    /* ✅ 4ª Métrica: Ilesos (Verde) */
    [data-testid="metric-container"]:nth-child(4) {
        background: linear-gradient(135deg, #e8f5e8 0%, #4caf50 100%) !important; /* Verde claro → escuro */
        color: white !important;                             /* Texto branco */
    }
    
    /* ===== ANIMAÇÕES SUAVES ===== */
    @keyframes slideIn {
        0% { opacity: 0; transform: translateX(-30px); }
        100% { opacity: 1; transform: translateX(0); }
    }
    
    @keyframes countUp {
        0% { transform: scale(0.8); opacity: 0; }
        50% { transform: scale(1.1); opacity: 0.8; }
        100% { transform: scale(1); opacity: 1; }
    }
    
    /* ===== SIDEBAR MELHORADO ===== */
    .stSidebar > div:first-child {
        background: linear-gradient(180deg, 
            var(--primary-color) 0%, 
            var(--secondary-color) 100%) !important;
        border-right: 4px solid var(--accent-color) !important;
    }
    
    /* ===== SELECTBOX DINÂMICO ===== */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.95) !important;
        border: 2px solid var(--secondary-color) !important;
        border-radius: 10px !important;
        transition: all 0.3s ease !important;
    }
    
    .stSelectbox > div > div:hover {
        border-color: var(--accent-color) !important;
        box-shadow: 0 4px 12px rgba(0, 102, 204, 0.3) !important;
    }
    
    /* =====================================================
       BOTÕES DINÂMICOS
       ===================================================== 
       Estiliza todos os botões do Streamlit com as cores PRF
       e efeitos de hover interativos
    */
    .stButton > button {
        background: linear-gradient(135deg,                  /* Fundo com gradiente diagonal */
            var(--secondary-color) 0%,                       /* Azul médio no início */
            var(--primary-color) 100%) !important;           /* Azul escuro no final */
        color: white !important;                             /* Texto sempre branco */
        border: none !important;                             /* Remove borda padrão */
        border-radius: 25px !important;                      /* Bordas bem arredondadas */
        padding: 0.75rem 2rem !important;                   /* Espaçamento interno generoso */
        font-weight: bold !important;                        /* Texto em negrito */
        transition: all 0.3s ease !important;               /* Transição suave */
        box-shadow: 0 4px 15px rgba(0, 102, 204, 0.3) !important; /* Sombra azulada */
    }
    
    /* 🖱️ Efeito quando o mouse passa sobre o botão */
    .stButton > button:hover {
        background: linear-gradient(135deg,                  /* Inverte as cores no hover */
            var(--accent-color) 0%,                          /* Dourado no início */
            var(--secondary-color) 100%) !important;         /* Azul no final */
        transform: translateY(-2px) !important;              /* Move ligeiramente para cima */
        box-shadow: 0 8px 25px rgba(255, 215, 0, 0.4) !important; /* Sombra dourada mais intensa */
    }
    
    /* =====================================================
       RESPONSIVIDADE PARA DISPOSITIVOS MÓVEIS
       ===================================================== 
       Ajusta o layout para telas menores (tablets e celulares)
       Ativa quando a largura da tela for menor que 768px
    */
    @media (max-width: 768px) {
        /* 📱 Ajusta o container principal para mobile */
        .main .block-container {
            padding: 1rem !important;                       /* Menos espaçamento interno */
            margin: 0.5rem !important;                      /* Menos margem externa */
        }
        
        /* 📱 Ajusta o emblema PRF para mobile */
        .stApp::after {
            font-size: 0.7rem !important;                   /* Fonte menor */
            padding: 0.5rem 1rem !important;                /* Menos padding */
            top: 10px !important;                            /* Mais próximo do topo */
            right: 10px !important;                          /* Mais próximo da borda */
        }
    }
    
    
    .st-emotion-cache-1vo6xi6 {
    width: 100%;
    height: auto;
    max-width: 100%;
    min-width: 1rem;
    position: relative;
    overflow: visible;
    color: white;
    
    
    .st-emotion-cache-3uj0rx h3 {
    font-size: 1.75rem;
    font-weight: 600;
    padding: 0.75rem 0px 1rem;
    background: transparent;
    border-radius: 20px;
    text-align: center;
    border: 2px solid rgba(255, 204, 0, 0.4);
    position: relative;
    overflow: hidden;
}
    .st-emotion-cache-ua1rfn {
    position: relative;
    background: transparent;
    padding-left: 22px;
    font-weight: bold;
    font-size: 1.1rem;
    letter-spacing: 1px;
    text-shadow: rgb(255, 251, 230) 1px 1px 0px;
}
    
    .st-emotion-cache-1s2v671 {
    font-size: 0.875rem;
    color: rgb(255, 255, 255);
    display: flex;
    visibility: visible;
    margin-bottom: 0.25rem;
    height: auto;
    min-height: 1.5rem;
    vertical-align: middle;
    flex-direction: row;
    -webkit-box-align: center;
    align-items: center;
}
    
    .st-emotion-cache-1v0mbdj a, .st-emotion-cache-1v0mbdj svg,
    .st-emotion-cache-13ejsyy a, .st-emotion-cache-13ejsyy svg {
    display: none !important;
}

h1 a, h2 a, h3 a, h4 a, h5 a, h6 a {
    display: none !important;
}

#ilesos,
#feridos,
#mortos,
#acidentes {
    border:none !important;
    padding-left: 0px;
    position: relative;
    color: rgb(34, 34, 34);
    margin: 0px;
    font-weight: bold;
    font-size: 0.5rem;
    letter-spacing: 1px;
    text-shadow: rgb(255, 251, 230) 1px 1px 0px;
    left: 0px;
    right: 0px;
    background: transparent !important;
}

    .st-emotion-cache-3uj0rx h3 {
        font-size: 1.75rem;
        font-weight: 600;
        padding: 0.75rem 0px 1rem;
        background: linear-gradient(135deg, rgb(0, 51, 102) 0%, rgb(0, 102, 204) 100%);
        border-radius: 20px;
        text-align: center;
        border: 2px solid rgba(255, 204, 0, 0.4);
        position: relative;
        overflow: hidden;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

###########################################################
# CONFIGURAÇÃO DE ESTILO PARA GRÁFICOS MATPLOTLIB E SEABORN
###########################################################
# Configurar estilo do matplotlib
plt.style.use('default')
sns.set_palette("husl")
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

###########################################################
# IMPORTAÇÃO DA CONFIGURAÇÃO DO BANCO DE DADOS
# Tenta importar as credenciais do arquivo config/config.py
###########################################################
# Importar configuração do banco
try:
    import sys
    import os
    sys.path.append(os.path.dirname(__file__))
    from config.config import DB_CONFIG
except ImportError:
    st.error("❌ Arquivo config.py não encontrado! Configure suas credenciais em config/config.py")
    st.info("📋 Copie config/config_example.py para config/config.py e preencha as credenciais.")
    st.stop()

###########################################################
# FUNÇÃO: get_connection_string
# Monta a string de conexão para o SQL Server (autenticação Windows ou SQL)
###########################################################
@st.cache_data
def get_connection_string(cfg):
    """Criar string de conexão para SQL Server"""
    if 'trusted_connection' in cfg:
        # Autenticação Windows
        params = urllib.parse.quote_plus(
            f"DRIVER={{{cfg['driver']}}};SERVER={cfg['server']};DATABASE={cfg['database']};Trusted_Connection=yes;TrustServerCertificate=yes"
        )
    else:
        # Autenticação SQL Server
        params = urllib.parse.quote_plus(
            f"DRIVER={{{cfg['driver']}}};SERVER={cfg['server']};DATABASE={cfg['database']};UID={cfg['uid']};PWD={cfg['pwd']};TrustServerCertificate=yes"
        )
    return f"mssql+pyodbc:///?odbc_connect={params}"

###########################################################
# FUNÇÃO: load_data_from_db
# Carrega e processa os dados do banco SQL Server
# Faz limpeza, padronização e enriquecimento dos dados
###########################################################
@st.cache_data
def load_data_from_db():
    """Carregar dados do SQL Server"""
    if not DB_CONFIG:
        st.error("Configuração do banco não encontrada")
        return None
    
    try:
        with st.spinner("🔄 Carregando dados do banco Dados_PRF..."):
            conn_str = get_connection_string(DB_CONFIG)
            engine = sqlalchemy.create_engine(conn_str)
            
            # Query unificada para ambas as tabelas
            query = """
            SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
                   causa_acidente, tipo_acidente, classificacao_acidente, 
                   fase_dia, condicao_metereologica, tipo_pista,
                   tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
                   tipo_envolvido, estado_fisico, idade, sexo,
                   ilesos, feridos_leves, feridos_graves, mortos,
                   regional, uop
            FROM Dados_2023 WHERE uf='PR' 
            UNION ALL 
            SELECT id_data_inversa, dia_semana, horario, uf, br, km, municipio, 
                   causa_acidente, tipo_acidente, classificacao_acidente, 
                   fase_dia, condicao_metereologica, tipo_pista,
                   tracado_via, tipo_veiculo, marca, ano_fabricacao_veiculo,
                   tipo_envolvido, estado_fisico, idade, sexo,
                   ilesos, feridos_leves, feridos_graves, mortos,
                   regional, uop
            FROM Dados_2024 WHERE uf='PR'
            """
            
            df = pd.read_sql_query(query, engine)
            
            # Processar dados de forma mais robusta
            df = df.rename(columns={'id_data_inversa': 'data_inversa'})
            df['data_inversa'] = pd.to_datetime(df['data_inversa'], errors='coerce')
            df['dia'] = df['data_inversa'].dt.day
            df['mes'] = df['data_inversa'].dt.month
            df['ano'] = df['data_inversa'].dt.year
            
            # Extrair hora de forma mais robusta
            def extrair_hora_segura(horario_str):
                try:
                    if pd.isna(horario_str) or horario_str is None:
                        return None
                    
                    # Converter para string se não for
                    horario_str = str(horario_str).strip()
                    
                    # Se contém dois pontos, é formato HH:MM
                    if ':' in horario_str:
                        hora_parts = horario_str.split(':')
                        hora = int(float(hora_parts[0]))
                        return hora if 0 <= hora <= 23 else None
                    
                    # Se é apenas um número
                    try:
                        hora = int(float(horario_str))
                        return hora if 0 <= hora <= 23 else None
                    except:
                        return None
                        
                except Exception:
                    return None
            
            df['hora'] = df['horario'].apply(extrair_hora_segura)
            
            # Limpar e padronizar dia_semana
            df['dia_semana'] = df['dia_semana'].astype(str).str.upper().str.strip()
            
            # Mapear possíveis variações dos dias da semana
            mapa_dias = {
                'SEGUNDA': 'SEGUNDA-FEIRA',
                'TERCA': 'TERÇA-FEIRA', 
                'TERÇA': 'TERÇA-FEIRA',
                'QUARTA': 'QUARTA-FEIRA',
                'QUINTA': 'QUINTA-FEIRA',
                'SEXTA': 'SEXTA-FEIRA',
                'SABADO': 'SÁBADO',
                'SÁBADO': 'SÁBADO',
                'DOMINGO': 'DOMINGO'
            }
            
            # Aplicar mapeamento
            for abrev, completo in mapa_dias.items():
                df.loc[df['dia_semana'].str.contains(abrev, na=False), 'dia_semana'] = completo
            
            # Processar km
            df['km_num'] = pd.to_numeric(df['km'], errors='coerce')
            
            # Criar coluna de gravidade
            df['gravidade_acidente'] = df.apply(lambda row: 
                'Com mortos' if row['mortos'] > 0 
                else 'Com feridos graves' if row['feridos_graves'] > 0 
                else 'Com feridos leves' if row['feridos_leves'] > 0 
                else 'Sem vítimas', axis=1)
            
            # Criar bins de idade
            df['faixa_etaria'] = pd.cut(df['idade'], 
                                       bins=[0, 17, 24, 34, 44, 59, 100], 
                                       labels=['0-17', '18-24', '25-34', '35-44', '45-59', '60+'],
                                       include_lowest=True)
            
            # Limpar dados nulos em campos importantes
            df = df.dropna(subset=['data_inversa'])
            
            return df
            
    except Exception as e:
        st.error(f"Erro ao conectar com o banco: {str(e)}")
        st.error("Verifique se o SQL Server está rodando e as credenciais estão corretas.")
        return None

###########################################################
# FUNÇÃO: apply_filters
# Aplica todos os filtros selecionados pelo usuário no sidebar
###########################################################
def apply_filters(df: pd.DataFrame, filters: Dict) -> pd.DataFrame:
    """Aplicar filtros aos dados"""
    filtered_df = df.copy()
    
    # Filtro de data
    if filters.get('data_inicio') and filters.get('data_fim'):
        filtered_df = filtered_df[
            (filtered_df['data_inversa'].dt.date >= filters['data_inicio']) &
            (filtered_df['data_inversa'].dt.date <= filters['data_fim'])
        ]
    
    # Filtro de municípios
    if filters.get('municipios'):
        filtered_df = filtered_df[filtered_df['municipio'].isin(filters['municipios'])]
    
    # Filtro de BR
    if filters.get('brs'):
        filtered_df = filtered_df[filtered_df['br'].isin(filters['brs'])]
    
    # Filtro de gravidade
    if filters.get('gravidade'):
        filtered_df = filtered_df[filtered_df['gravidade_acidente'].isin(filters['gravidade'])]
    
    # Filtro de fase do dia
    if filters.get('fase_dia'):
        filtered_df = filtered_df[filtered_df['fase_dia'].isin(filters['fase_dia'])]
    
    # Filtro de causa
    if filters.get('causas'):
        filtered_df = filtered_df[filtered_df['causa_acidente'].isin(filters['causas'])]
    
    # Filtro de tipo de veículo
    if filters.get('tipos_veiculo'):
        filtered_df = filtered_df[filtered_df['tipo_veiculo'].isin(filters['tipos_veiculo'])]
    
    # Filtro de dia da semana
    if filters.get('dias_semana'):
        filtered_df = filtered_df[filtered_df['dia_semana'].isin(filters['dias_semana'])]
        
    return filtered_df

###########################################################
# FUNÇÃO: build_sidebar_filters
# Monta o sidebar interativo com todos os filtros disponíveis
# Inclui imagem, títulos, selects e botão de limpar
###########################################################
def build_sidebar_filters(df: pd.DataFrame) -> Dict:
    """Construir sidebar com filtros"""
    
    # Carregar e exibir a imagem da PRF no topo do sidebar
    prf_image_path = "assets/PRF.png"
    if os.path.exists(prf_image_path):
        try:
            with open(prf_image_path, "rb") as img_file:
                prf_base64 = base64.b64encode(img_file.read()).decode()
            
            st.sidebar.markdown(f"""
            <div style="text-align: center; padding: 1rem; margin-bottom: 1rem; 
                        background: linear-gradient(135deg, rgba(0, 51, 102, 0.2) 0%, rgba(255, 204, 0, 0.1) 100%);
                        border-radius: 15px; border: 2px solid rgba(255, 204, 0, 0.3);">
                <img src="data:image/png;base64,{prf_base64}" 
                     style="max-width: 90%; height: auto; max-height: 100px; border-radius: 10px; 
                            box-shadow: 0 6px 15px rgba(0,0,0,0.4); margin-bottom: 1rem;
                            border: 3px solid rgba(255, 204, 0, 0.6);">
                <h1 style="color: #FFD700; text-shadow: 2px 2px 4px rgba(0,0,0,0.8); margin: 0.5rem 0; 
                           font-size: 1.3rem; font-weight: bold;">FILTROS</h1>
                <p style="color: rgba(255,255,255,0.95); text-shadow: 1px 1px 2px rgba(0,0,0,0.6); 
                          margin: 0; font-weight: bold; font-size: 0.9rem;">Polícia Rodoviária Federal</p>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            # Fallback caso a imagem não possa ser carregada
            st.sidebar.markdown("""
            <div style="text-align: center; padding: 1rem; margin-bottom: 1rem;">
                <h1 style="color: white !important; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">FILTROS</h1>
                <p style="color: rgba(255,255,255,0.9); text-shadow: 1px 1px 2px rgba(0,0,0,0.5);">Dashboard PRF</p>
            </div>
            """, unsafe_allow_html=True)
    else:
        # Fallback caso o arquivo não exista
        st.sidebar.markdown("""
        <div style="text-align: center; padding: 1rem; margin-bottom: 1rem;">
            <h1 style="color: white; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">🔍 FILTROS</h1>
            <p style="color: rgba(255,255,255,0.9); text-shadow: 1px 1px 2px rgba(0,0,0,0.5);">Dashboard PRF</p>
        </div>
        """, unsafe_allow_html=True)
    
    filters = {}
    
    # Filtro de período
    st.sidebar.subheader("Período")
    data_min = df['data_inversa'].min().date()
    data_max = df['data_inversa'].max().date()
    
    # Inputs de data um embaixo do outro e maiores
    st.markdown("""
        <style>
        .stDateInput > div > input {
            min-width: 160px !important;
            font-size: 1.1rem !important;
            padding: 0.5em 1em !important;
        }
        </style>
    """, unsafe_allow_html=True)
    filters['data_inicio'] = st.sidebar.date_input(
        "Data Início",
        value=data_min,
        min_value=data_min,
        max_value=data_max,
        key="data_inicio_sidebar",
        format="DD/MM/YYYY"
    )
    filters['data_fim'] = st.sidebar.date_input(
        "Data Fim",
        value=data_max,
        min_value=data_min,
        max_value=data_max,
        key="data_fim_sidebar",
        format="DD/MM/YYYY"
    )
    
    st.sidebar.markdown("---")
    
    # Filtro de municípios
    st.sidebar.subheader("Localização")
    municipios_disponiveis = sorted(df['municipio'].dropna().unique())
    filters['municipios'] = st.sidebar.multiselect(
        "Municípios",
        options=municipios_disponiveis,
        default=[],
        placeholder="Selecione os municípios"
    )
    
    # Filtro de BR
    brs_disponiveis = sorted(df['br'].dropna().unique())
    filters['brs'] = st.sidebar.multiselect(
        "Rodovias (BR)",
        options=brs_disponiveis,
        default=[],
        placeholder="Selecione as rodovias"
    )
    
    st.sidebar.markdown("---")
    
    # Filtro de gravidade
    st.sidebar.subheader("Gravidade")
    gravidades_disponiveis = df['gravidade_acidente'].unique()
    filters['gravidade'] = st.sidebar.multiselect(
        "Tipo de Gravidade",
        options=gravidades_disponiveis,
        default=[],
        placeholder="Selecione os tipos de gravidade"
    )
    
    # Filtro de fase do dia
    st.sidebar.subheader("Condições")
    fases_disponiveis = df['fase_dia'].dropna().unique()
    filters['fase_dia'] = st.sidebar.multiselect(
        "Fase do Dia",
        options=fases_disponiveis,
        default=[],
        placeholder="Selecione as fases do dia"
    )
    
    st.sidebar.markdown("---")
    
    # Filtro de causas (top 15)
    st.sidebar.subheader("Causas")
    top_causas = df['causa_acidente'].value_counts().head(15).index.tolist()
    filters['causas'] = st.sidebar.multiselect(
        "Principais Causas",
        options=top_causas,
        default=[],
        placeholder="Selecione as principais causas"
    )
    
    # Filtro de veículos (top 10)
    st.sidebar.subheader("Veículos")
    top_veiculos = df['tipo_veiculo'].value_counts().head(10).index.tolist()
    filters['tipos_veiculo'] = st.sidebar.multiselect(
        "Tipos de Veículo",
        options=top_veiculos,
        default=[],
        placeholder="Selecione os tipos de veículo"
    )
    
    # Filtro de dia da semana
    st.sidebar.subheader("Temporalidade")
    dias_semana = ['SEGUNDA-FEIRA', 'TERÇA-FEIRA', 'QUARTA-FEIRA', 'QUINTA-FEIRA', 'SEXTA-FEIRA', 'SÁBADO', 'DOMINGO']
    filters['dias_semana'] = st.sidebar.multiselect(
        "Dias da Semana",
        options=dias_semana,
        default=[],
        placeholder="Selecione os dias da semana"
    )
    
    # Botão para limpar filtros
    st.sidebar.markdown("---")
    if st.sidebar.button("Limpar os Filtros"):
        st.rerun()
           
    return filters

###########################################################
# FUNÇÃO: create_kpis
# Exibe os principais KPIs (placas amarelas): acidentes, mortos, feridos, ilesos
# Cada KPI é um card estilizado como placa de advertência
###########################################################
def create_kpis(df: pd.DataFrame):
    """Criar KPIs principais"""
    col1, col2, col3, col4 = st.columns(4)
    
    # Agrupa pelas mesmas chaves do SQL para contar acidentes únicos
    # Ajusta para agrupar apenas pelas colunas que existem no DataFrame
    all_group_cols = [
        'data_inversa', 'horario', 'uf', 'br', 'km', 'municipio',
        'causa_acidente', 'tipo_acidente', 'classificacao_acidente',
        'fase_dia', 'sentido_via', 'condicao_metereologica', 'tipo_pista',
        'tracado_via', 'regional', 'delegacia', 'uop'
    ]
    group_cols = [col for col in all_group_cols if col in df.columns]
    grouped = df.groupby(group_cols, dropna=False, as_index=False).agg({
        'ilesos': 'sum',
        'feridos_leves': 'sum',
        'feridos_graves': 'sum',
        'mortos': 'sum'
    })
    total_acidentes = len(grouped)
    total_mortos = int(grouped['mortos'].sum())
    total_feridos = int((grouped['feridos_leves'] + grouped['feridos_graves']).sum())
    total_ilesos = int(grouped['ilesos'].sum())
    
    kpi_card_style = """
        width: 150px;
        height: 150px;
        background: #ffe600;
        border: 5px solid #222;
        box-shadow: 0 8px 32px rgba(0,0,0,0.35), 0 2px 8px rgba(255,230,0,0.10), inset 0 1px 0 #fffbe6;
        padding: 0;
        margin: 0;
        position: relative;
        text-align: center;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        transform: rotate(45deg);
        transition: all 0.3s ease;
    """
    kpi_inner_style = """
        transform: rotate(-45deg);
        width: 100%;
        height: 100%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    """
    kpi_title_style = "position: relative; color: #222; margin: 0; font-weight: bold; font-size: 1.1rem; letter-spacing: 1px; text-shadow: 1px 1px 0 #fffbe6; left: 0px; right: 0;"
    kpi_value_style = "position: relative; color: #222; margin: 0; font-size: 2.2rem; font-weight: bold; text-shadow: 1px 1px 0 #fffbe6; left: 13px; right: 0;"

    with col1:
        st.markdown(f"""
        <div style='{kpi_card_style}'>
            <div style='{kpi_inner_style}'>
                <h3 style='{kpi_title_style}'>Acidentes</h3>
                <h2 style='{kpi_value_style}'>{total_acidentes:,}</h2>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div style='{kpi_card_style}'>
            <div style='{kpi_inner_style}'>
                <h3 style='{kpi_title_style}'>Mortos</h3>
                <h2 style='{kpi_value_style}'>{total_mortos:,}</h2>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div style='{kpi_card_style}'>
            <div style='{kpi_inner_style}'>
                <h3 style='{kpi_title_style}'>Feridos</h3>
                <h2 style='{kpi_value_style}'>{total_feridos:,}</h2>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div style='{kpi_card_style}'>
            <div style='{kpi_inner_style}'>
                <h3 style='{kpi_title_style}'>Ilesos</h3>
                <h2 style='{kpi_value_style}'>{total_ilesos:,}</h2>
            </div>
        </div>
        """, unsafe_allow_html=True)

###########################################################
# FUNÇÃO: plot_pie_chart
# Cria gráfico de pizza customizado para proporções
###########################################################
# Função auxiliar para ajustar labels do gráfico de pizza
def ajustar_labels_pie(labels):
    labels_ajustados = []
    for label in labels:
        if label == "Com feridos leves":
            labels_ajustados.append("Com feridos\nleves")
        elif label == "Sem vítimas":
            labels_ajustados.append("Sem\nvítimas")
        elif label == "Com feridos graves":
            labels_ajustados.append("Com feridos\ngraves")
        elif label == "Com mortos":
            labels_ajustados.append("Com mortos")
        elif label == "Pleno dia":
            labels_ajustados.append("Pleno dia")
        elif label == "Plena Noite":
            labels_ajustados.append("Plena Noite")
        else:
            labels_ajustados.append(label)
    return labels_ajustados

def plot_pie_chart(data, title, colors=None):
    """Criar gráfico de pizza"""
    # Fundo igual ao título: gradiente azul
    # Fixar tamanho e proporção para manter ambos os gráficos do mesmo tamanho
    fig, ax = plt.subplots(figsize=(8, 8), dpi=100, facecolor='#003366')
    if colors is None:
        colors = ['#d32f2f', '#ff6f00', '#ffd600', '#32a852',  "#3a333d", '#1976d2'][:len(data)]

    # Garantir aspecto 1:1 (círculo perfeito) e margens consistentes
    try:
        ax.set_box_aspect(1)
    except Exception:
        ax.set_aspect('equal', adjustable='box')
    ax.margins(0.02)

    # Ajustar labels para quebra de linha
    labels_ajustados = ajustar_labels_pie(data.index)


    wedges, texts, autotexts = ax.pie(
        data.values,
        labels=labels_ajustados,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        radius=1.0,
        labeldistance=1.1,
        pctdistance=0.7,
        normalize=True,
        textprops={'color': 'white', 'weight': 'bold', 'fontsize': 16}
    )

    # Ajustar posição dos percentuais para ficarem abaixo das labels específicas
    for i, (autotext, label) in enumerate(zip(autotexts, labels_ajustados)):
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(18)
        # Ajusta apenas para as fatias desejadas
        if label.replace('\n', ' ') in ["Com mortos", "Com feridos graves"]:
            # Pega o ângulo do centro da fatia
            ang = (wedges[i].theta2 + wedges[i].theta1) / 2.0
            # Converte para radianos
            ang_rad = ang * 3.14159 / 180.0
            # Calcula nova posição: um pouco mais afastado do centro e mais "abaixo" da label
            x = 1.22 * np.cos(ang_rad)
            y = 1.20 * np.sin(ang_rad) - 0.13  # desloca para baixo
            autotext.set_position((x, y))
        elif label.replace('\n', ' ') in ["Amanhecer", "Anoitecer"]:
            ang = (wedges[i].theta2 + wedges[i].theta1) / 2.0
            ang_rad = ang * 3.14159 / 180.0
            x = 1.22 * np.cos(ang_rad)
            y = 1.12 * np.sin(ang_rad) - 0.08  # desloca para baixo
            autotext.set_position((x, y))

    # Deixar texto das labels em branco e negrito
    for i, text in enumerate(texts):
        text.set_color('white')
        text.set_fontweight('bold')
        text.set_fontsize(16)
        # Ajustar posição do label "Com mortos" mais para o lado
        if labels_ajustados[i].replace('\n', ' ') == "Com mortos":
            x, y = text.get_position()
            text.set_position((x + 0.18, y))
        elif labels_ajustados[i].replace('\n', ' ') == "Com feridos graves":
            x, y = text.get_position()
            text.set_position((x + 0.25, y - 0.10))
        elif labels_ajustados[i].replace('\n', ' ') == "Amanhecer":
            # Pega a posição atual
            x, y = text.get_position()
            # Move mais para a direita (aumenta x)
            text.set_position((x + 0.15, y))
        elif labels_ajustados[i].replace('\n', ' ') == "Anoitecer":
            x, y = text.get_position()
            text.set_position((x + 0.20, y - 0.09))

    # Fundo do gráfico igual ao título
    ax.set_facecolor('#003366')
    fig.patch.set_facecolor('#003366')

    # Título branco
    ax.set_title(title, fontsize=20, fontweight='bold', pad=20, color='white')

    # Controlar margens para manter mesmo tamanho em colunas do Streamlit
    fig.subplots_adjust(left=0.05, right=0.95, top=0.88, bottom=0.00)
    return fig

###########################################################
# FUNÇÃO: plot_bar_chart
# Cria gráfico de barras horizontal ou vertical, com valores
###########################################################
def plot_bar_chart(data, title, horizontal=True, show_values=True):
    """Criar gráfico de barras"""
    fig, ax = plt.subplots(figsize=(7, 4), facecolor='#003366')
    import textwrap
    fundo_escuro = True
    cor_texto = 'white' if fundo_escuro else '#222'
    cor_valor = 'white' if fundo_escuro else '#222'
    cor_label = 'white' if fundo_escuro else '#222'
    max_label_len = 30  # quebra de linha a cada 30 caracteres
    # Paleta fixa para padronização
    bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
    if horizontal:
        bars = ax.barh(range(len(data)), data.values, color=bar_colors[:len(data)])
        # Exibe a descrição completa, com quebra de linha automática a cada 30 caracteres
        ylabels = ["\n".join(textwrap.wrap(str(lbl), max_label_len, break_long_words=False, replace_whitespace=False)) for lbl in data.index]
        ax.set_yticks(range(len(data)))
        ax.set_yticklabels(ylabels, color=cor_label, fontweight='bold', fontsize=5)
        ax.set_xlabel('Quantidade', color=cor_label)
        ax.invert_yaxis()
        # Ajusta a margem esquerda para comportar textos longos
        max_lines = max([len(lbl.split('\n')) for lbl in ylabels])
        left_margin = 0.18 + 0.04 * (max_lines-1)
        plt.subplots_adjust(left=min(left_margin, 0.5))
        if show_values:
            for i, bar in enumerate(bars):
                width = bar.get_width()
                ax.text(width + max(data.values)*0.01, bar.get_y() + bar.get_height()/2, 
                       f'{int(width):,}', ha='left', va='center', fontweight='bold', color=cor_valor, fontsize=5)
    else:
        bars = ax.bar(range(len(data)), data.values, color=bar_colors[:len(data)])
        xlabels = ["\n".join(textwrap.wrap(str(lbl), max_label_len)) for lbl in data.index]
        ax.set_xticks(range(len(data)))
        ax.set_xticklabels(xlabels, rotation=45, ha='right', color=cor_label, fontweight='bold', fontsize=8)
        ax.set_ylabel('Quantidade', color=cor_label)
        plt.subplots_adjust(bottom=0.32)  # aumenta espaço inferior para labels longas
        if show_values:
            for i, bar in enumerate(bars):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height + max(data.values)*0.01, 
                       f'{int(height):,}', ha='center', va='bottom', fontweight='bold', color=cor_valor, fontsize=5)
    ax.set_title(title, fontsize=12, fontweight='bold', pad=20, color=cor_texto)
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#003366')
    fig.patch.set_facecolor('#003366')
    ax.xaxis.label.set_color(cor_label)
    ax.yaxis.label.set_color(cor_label)
    ax.tick_params(axis='x', colors=cor_label, labelsize=5)
    ax.tick_params(axis='y', colors=cor_label, labelsize=5)
    for label in ax.get_yticklabels() + ax.get_xticklabels():
        label.set_color(cor_label)
        label.set_fontweight('bold')
    plt.tight_layout()
    return fig

###########################################################
# FUNÇÃO: plot_time_series
# Cria gráfico de linha mostrando evolução dos acidentes ao longo do tempo
###########################################################
def plot_time_series(df):
    """Criar gráfico de evolução temporal"""
    df_temp = df.copy()
    df_temp['mes_ano'] = df_temp['data_inversa'].dt.to_period('M')
    serie_temporal = df_temp.groupby('mes_ano').size().reset_index(name='count')
    serie_temporal['mes_ano_str'] = serie_temporal['mes_ano'].astype(str)
    
    fig, ax = plt.subplots(figsize=(16, 8), facecolor='#003366')
    ax.plot(serie_temporal['mes_ano_str'], serie_temporal['count'], 
           marker='o', linewidth=3, markersize=8, color='#2E8B57')
    
    ax.set_title('Evolução Temporal dos Acidentes', fontsize=18, fontweight='bold', pad=20, color='white')
    ax.set_xlabel('Período (Mês/Ano)', fontsize=14, color='white')
    ax.set_ylabel('Número de Acidentes', fontsize=14, color='white')
    ax.tick_params(axis='x', rotation=45, colors='white')
    ax.tick_params(axis='y', colors='white')
    for label in ax.get_yticklabels() + ax.get_xticklabels():
        label.set_color('white')
        label.set_fontweight('bold')
    ax.grid(True, alpha=0.3)
    ax.set_facecolor('#003366')
    fig.patch.set_facecolor('#003366')
    
    # Destacar pontos máximos e mínimos
    max_idx = serie_temporal['count'].idxmax()
    min_idx = serie_temporal['count'].idxmin()
    
    ax.scatter(serie_temporal.iloc[max_idx]['mes_ano_str'], 
              serie_temporal.iloc[max_idx]['count'], 
              color='red', s=100, zorder=5, label=f'Máximo: {serie_temporal.iloc[max_idx]["count"]}')
    ax.scatter(serie_temporal.iloc[min_idx]['mes_ano_str'], 
              serie_temporal.iloc[min_idx]['count'], 
              color='blue', s=100, zorder=5, label=f'Mínimo: {serie_temporal.iloc[min_idx]["count"]}')
    
    ax.legend()
    plt.tight_layout()
    return fig

###########################################################
# FUNÇÃO: plot_heatmap_horas_dias
# Cria heatmap de acidentes por hora e dia da semana
###########################################################
def plot_heatmap_horas_dias(df):
    """Criar heatmap de acidentes por hora e dia da semana"""
    try:
        # Verificar se há dados
        if len(df) == 0:
            fig, ax = plt.subplots(figsize=(16, 8), facecolor='#003366')
            ax.text(0.5, 0.5, 'Sem dados para gerar o heatmap', 
                    horizontalalignment='center', verticalalignment='center', 
                    transform=ax.transAxes, fontsize=14)
            ax.set_title('Distribuição de Acidentes por Hora e Dia da Semana', fontsize=12, fontweight='bold', color='white')
            ax.set_facecolor('#003366')
            fig.patch.set_facecolor('#003366')
            return fig
        
        # Verificar se as colunas necessárias existem
        if 'hora' not in df.columns or 'dia_semana' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Colunas necessárias não encontradas', 
                    horizontalalignment='center', verticalalignment='center', 
                    transform=ax.transAxes, fontsize=14)
            ax.set_title('Distribuição de Acidentes por Hora e Dia da Semana', fontsize=12, fontweight='bold')
            return fig
        
        # Filtrar dados válidos
        df_limpo = df.copy()
        df_limpo = df_limpo.dropna(subset=['hora', 'dia_semana'])
        df_limpo = df_limpo[df_limpo['hora'].notna() & df_limpo['dia_semana'].notna()]
        
        # Converter hora para inteiro
        df_limpo['hora'] = pd.to_numeric(df_limpo['hora'], errors='coerce')
        df_limpo = df_limpo.dropna(subset=['hora'])
        df_limpo = df_limpo[(df_limpo['hora'] >= 0) & (df_limpo['hora'] <= 23)]
        df_limpo['hora'] = df_limpo['hora'].astype(int)
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos após limpeza', 
                    horizontalalignment='center', verticalalignment='center', 
                    transform=ax.transAxes, fontsize=14)
            ax.set_title('Distribuição de Acidentes por Hora e Dia da Semana', fontsize=16, fontweight='bold')
            return fig
        
        # Criar contagem de acidentes por hora e dia
        contagem = df_limpo.groupby(['dia_semana', 'hora']).size().reset_index(name='acidentes')
        
        # Criar matriz pivot
        matriz = contagem.pivot_table(values='acidentes', index='dia_semana', columns='hora', fill_value=0)
        
        # Ordem dos dias da semana
        dias_ordem = ['SEGUNDA-FEIRA', 'TERÇA-FEIRA', 'QUARTA-FEIRA', 'QUINTA-FEIRA', 'SEXTA-FEIRA', 'SÁBADO', 'DOMINGO']
        
        # Reordenar apenas os dias que existem
        dias_existentes = [dia for dia in dias_ordem if dia in matriz.index]
        if dias_existentes:
            matriz = matriz.reindex(dias_existentes)
        
        # Garantir que todas as horas estão presentes
        todas_horas = list(range(24))
        for hora in todas_horas:
            if hora not in matriz.columns:
                matriz[hora] = 0
        
        # Reordenar colunas por hora
        matriz = matriz.reindex(sorted(matriz.columns), axis=1)

        # Criar o gráfico
        fig, ax = plt.subplots(figsize=(12, 6), facecolor='#003366')

        # Usar imshow para criar o heatmap
        im = ax.imshow(matriz.values, cmap='YlOrRd', aspect='auto', interpolation='nearest')

        # Configurar eixos
        ax.set_xticks(range(len(matriz.columns)))
        ax.set_yticks(range(len(matriz.index)))
        ax.set_xticklabels([f'{h:02d}h' for h in matriz.columns])
        ax.set_yticklabels([dia[:3] for dia in matriz.index])

        # Adicionar colorbar
        cbar = plt.colorbar(im, ax=ax)
        cbar.set_label('Número de Acidentes', rotation=270, labelpad=20, color='white', fontsize=10, fontweight='bold')
        # Deixar ticks e valores da colorbar em branco
        cbar.ax.yaxis.set_tick_params(color='white')
        plt.setp(cbar.ax.yaxis.get_ticklabels(), color='white', fontweight='bold')

        # Adicionar valores nas células
        max_val = matriz.values.max() if matriz.values.max() > 0 else 1
        for i in range(len(matriz.index)):
            for j in range(len(matriz.columns)):
                valor = int(matriz.iloc[i, j])
                if valor > 0:  # Só mostrar valores > 0
                    cor = 'white' if valor > max_val/2 else 'black'
                    ax.text(j, i, str(valor), ha='center', va='center', 
                           color=cor, fontsize=8, fontweight='bold')
        
        ax.set_title('Distribuição de Acidentes por Hora e Dia da Semana', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xlabel('Hora do Dia', fontsize=14, color='white')
        ax.set_ylabel('Dia da Semana', fontsize=14, color='white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro ao gerar heatmap: {str(e)}', 
                horizontalalignment='center', verticalalignment='center', 
                transform=ax.transAxes, fontsize=14, color='red')
        ax.set_title('Erro no Heatmap', fontsize=16, fontweight='bold')
        return fig

###########################################################
# FUNÇÃO: plot_acidentes_fase_dia
# Gráfico de barras: acidentes por dia da semana e fase do dia
###########################################################
def plot_acidentes_fase_dia(df):
    """1. Acidentes por dia da semana x fase do dia"""
    try:
        if len(df) == 0 or 'dia_semana' not in df.columns or 'fase_dia' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 8))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Criar contagem agrupada
        contagem = df.groupby(['dia_semana', 'fase_dia']).size().reset_index(name='Total_Acidentes')
        contagem_pivot = contagem.pivot(index='dia_semana', columns='fase_dia', values='Total_Acidentes').fillna(0)
        
        # Ordem dos dias
        dias_ordem = ['SEGUNDA-FEIRA', 'TERÇA-FEIRA', 'QUARTA-FEIRA', 'QUINTA-FEIRA', 'SEXTA-FEIRA', 'SÁBADO', 'DOMINGO']
        dias_existentes = [dia for dia in dias_ordem if dia in contagem_pivot.index]
        
        if dias_existentes:
            contagem_pivot = contagem_pivot.reindex(dias_existentes)
        
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        # Garantir que cada categoria (fase do dia) receba sempre a mesma cor
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(contagem_pivot.columns)}
        contagem_pivot.plot(kind='bar', ax=ax, width=0.8, color=[color_map[cat] for cat in contagem_pivot.columns])
        ax.set_title('Acidentes por Dia da Semana x Fase do Dia', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xlabel('Dia da Semana', fontsize=14, color='white')
        ax.set_ylabel('Número de Acidentes', fontsize=14, color='white')
        ax.legend(title='Fase do Dia', bbox_to_anchor=(1.05, 1), loc='upper left', labelcolor='black')
        ax.tick_params(axis='x', rotation=45, colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

###########################################################
# FUNÇÃO: plot_top_municipios_mortes
# Gráfico de barras: top 10 municípios com mais mortes
###########################################################
def plot_top_municipios_mortes(df):
    """3. Top 10 municípios com mais mortes"""
    try:
        if len(df) == 0 or 'municipio' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Agrupar por município e somar mortes
        mortes_municipio = df.groupby('municipio')['mortos'].sum().sort_values(ascending=False).head(10)
        
        if len(mortes_municipio) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Nenhum município com mortes registradas', ha='center', va='center', transform=ax.transAxes)
            return fig

        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(mortes_municipio.index)}
        bars = ax.barh(range(len(mortes_municipio)), mortes_municipio.values, color=[color_map[cat] for cat in mortes_municipio.index])
        ax.set_yticks(range(len(mortes_municipio)))
        ax.set_yticklabels(mortes_municipio.index)
        ax.set_xlabel('Total de Mortos')
        ax.set_title('Top 10 Municípios com Mais Mortes', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.invert_yaxis()
        
        # Adicionar valores nas barras
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                   f'{int(width)}', ha='left', va='center', fontweight='bold', color='white')
        
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

###########################################################
# FUNÇÃO: plot_horarios_fatais
# Gráfico de barras: horários com mais mortes
###########################################################
def plot_horarios_fatais(df):
    """15. Horários mais fatais (comparação)"""
    try:
        if len(df) == 0 or 'hora' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Limpar dados de hora
        df_limpo = df.copy()
        df_limpo['hora'] = pd.to_numeric(df_limpo['hora'], errors='coerce')
        df_limpo = df_limpo.dropna(subset=['hora'])
        df_limpo = df_limpo[(df_limpo['hora'] >= 0) & (df_limpo['hora'] <= 23)]
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos de hora', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Agrupar por hora e somar mortes
        mortes_hora = df_limpo.groupby('hora')['mortos'].sum().sort_index()

        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars = ax.bar(mortes_hora.index, mortes_hora.values, color=bar_colors[:len(mortes_hora)], alpha=0.7, width=0.8)
        ax.set_xlabel('Hora do Dia')
        ax.set_ylabel('Total de Mortos')
        ax.set_title('Horários Mais Fatais - Total de Mortes por Hora', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_xticks(range(0, 24, 2))
        ax.set_xticklabels([f'{h:02d}h' for h in range(0, 24, 2)])
        ax.grid(True, alpha=0.3, axis='y')

        # Destacar horário mais fatal
        max_idx = mortes_hora.idxmax()
        max_val = mortes_hora.max()
        ax.bar(max_idx, max_val, color='red', alpha=1.0, width=0.8)
        ax.text(max_idx, max_val + max_val*0.02, f'Pico: {int(max_val)}', 
               ha='center', va='bottom', fontweight='bold', color='red')

        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

###########################################################
# FUNÇÃO: plot_distribuicao_horaria
# Gráfico de barras: distribuição dos acidentes por hora
###########################################################
def plot_distribuicao_horaria(df):
    """5. Distribuição horária dos acidentes"""
    try:
        if len(df) == 0 or 'hora' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Limpar dados de hora
        df_limpo = df.copy()
        df_limpo['hora'] = pd.to_numeric(df_limpo['hora'], errors='coerce')
        df_limpo = df_limpo.dropna(subset=['hora'])
        df_limpo = df_limpo[(df_limpo['hora'] >= 0) & (df_limpo['hora'] <= 23)]
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos de hora', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Contar acidentes por hora
        acidentes_hora = df_limpo.groupby('hora').size().sort_index()

        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars = ax.bar(acidentes_hora.index, acidentes_hora.values, color=bar_colors[:len(acidentes_hora)], alpha=0.7, width=0.8)
        ax.set_xlabel('Hora do Dia')
        ax.set_ylabel('Total de Acidentes')
        ax.set_title('Distribuição Horária dos Acidentes', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_xticks(range(0, 24, 2))
        ax.set_xticklabels([f'{h:02d}h' for h in range(0, 24, 2)])
        ax.grid(True, alpha=0.3, axis='y')

        # Destacar horário com mais acidentes
        max_idx = acidentes_hora.idxmax()
        max_val = acidentes_hora.max()
        ax.bar(max_idx, max_val, color='orange', alpha=1.0, width=0.8)
        ax.text(max_idx, max_val + max_val*0.02, f'Pico: {int(max_val)}', 
               ha='center', va='bottom', fontweight='bold', color='orange')

        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_condicao_meteo_tipo_acidente(df):
    """4. Relação entre condição meteorológica e tipo de acidente"""
    try:
        if len(df) == 0 or 'condicao_metereologica' not in df.columns or 'tipo_acidente' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Criar contagem agrupada - pegar top 6 de cada
        df_limpo = df.dropna(subset=['condicao_metereologica', 'tipo_acidente'])
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Pegar top condições meteorológicas e tipos de acidente
        top_condicoes = df_limpo['condicao_metereologica'].value_counts().head(4).index
        top_tipos = df_limpo['tipo_acidente'].value_counts().head(6).index
        
        # Filtrar apenas os tops
        df_filtrado = df_limpo[
            (df_limpo['condicao_metereologica'].isin(top_condicoes)) &
            (df_limpo['tipo_acidente'].isin(top_tipos))
        ]
        
        contagem = df_filtrado.groupby(['condicao_metereologica', 'tipo_acidente']).size().reset_index(name='Total')
        contagem_pivot = contagem.pivot(index='condicao_metereologica', columns='tipo_acidente', values='Total').fillna(0)

        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(contagem_pivot.columns)}
        contagem_pivot.plot(kind='bar', ax=ax, width=0.8, color=[color_map[cat] for cat in contagem_pivot.columns])
        ax.set_title('Condição Meteorológica x Tipo de Acidente (Top Categorias)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_xlabel('Condição Meteorológica', fontsize=12)
        ax.set_ylabel('Número de Acidentes', fontsize=12)
        ax.legend(title='Tipo de Acidente', bbox_to_anchor=(1.05, 1), loc='upper left')
        ax.tick_params(axis='x', rotation=45)
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_tipos_pista_mortos(df):
    """6. Tipos de pista com mais mortos"""
    try:
        if len(df) == 0 or 'tipo_pista' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Agrupar por tipo de pista
        df_limpo = df.dropna(subset=['tipo_pista'])
        pista_stats = df_limpo.groupby('tipo_pista').agg({
            'mortos': 'sum',
            'tipo_pista': 'count'  # contagem de acidentes
        }).rename(columns={'tipo_pista': 'Total_Acidentes'})
        
        pista_stats['Percentual_Mortalidade'] = (pista_stats['mortos'] / pista_stats['Total_Acidentes'] * 100).round(2)
        pista_stats = pista_stats.sort_values('Percentual_Mortalidade', ascending=False)
        
        if len(pista_stats) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos', ha='center', va='center', transform=ax.transAxes)
            return fig

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4), facecolor='#003366')

        # Gráfico 1: Total de mortos por tipo de pista
        mortos_ordenado = pista_stats.sort_values('mortos', ascending=True)
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(mortos_ordenado.index)}
        bars1 = ax1.barh(range(len(mortos_ordenado)), mortos_ordenado['mortos'], color=[color_map[cat] for cat in mortos_ordenado.index], alpha=0.7)
        ax1.set_yticks(range(len(mortos_ordenado)))
        ax1.set_yticklabels(mortos_ordenado.index)
        ax1.set_xlabel('Total de Mortos')
        ax1.set_title('Total de Mortos por Tipo de Pista', fontweight='bold', color='white')
        ax1.set_facecolor('#003366')
        ax1.xaxis.label.set_color('white')
        ax1.yaxis.label.set_color('white')
        ax1.tick_params(axis='x', colors='white')
        ax1.tick_params(axis='y', colors='white')
        for label in ax1.get_yticklabels() + ax1.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        
        # Adicionar valores
        for i, bar in enumerate(bars1):
            width = bar.get_width()
            if width > 0:
                ax1.text(width + width*0.02, bar.get_y() + bar.get_height()/2, 
                         f'{int(width)}', ha='left', va='center', fontweight='bold', color='white')
        
        # Gráfico 2: Taxa de mortalidade
        taxa_ordenada = pista_stats.head(8)  # Top 8 para não ficar muito poluído
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars2 = ax2.bar(range(len(taxa_ordenada)), taxa_ordenada['Percentual_Mortalidade'], 
                   color=bar_colors[:len(taxa_ordenada)], alpha=0.7)
        ax2.set_xticks(range(len(taxa_ordenada)))
        ax2.set_xticklabels([t[:15] + '...' if len(t) > 15 else t for t in taxa_ordenada.index], rotation=45, ha='right')
        ax2.set_ylabel('Taxa de Mortalidade (%)')
        ax2.set_title('Taxa de Mortalidade por Tipo de Pista', fontweight='bold', color='white')
        ax2.set_facecolor('#003366')
        ax2.xaxis.label.set_color('white')
        ax2.yaxis.label.set_color('white')
        ax2.tick_params(axis='x', colors='white')
        ax2.tick_params(axis='y', colors='white')
        for label in ax2.get_yticklabels() + ax2.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        
        # Adicionar valores
        for i, bar in enumerate(bars2):
            height = bar.get_height()
            if height > 0:
                ax2.text(bar.get_x() + bar.get_width()/2, height + height*0.02, 
                         f'{height:.1f}%', ha='center', va='bottom', fontweight='bold', color='white')
        
        plt.suptitle('Análise de Mortalidade por Tipo de Pista', fontsize=18, fontweight='bold', y=1.02, color='white')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_faixa_etaria(df):
    """7. Faixa etária mais envolvida em acidentes"""
    try:
        if len(df) == 0 or 'idade' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Limpar dados de idade
        df_limpo = df.copy()
        df_limpo['idade'] = pd.to_numeric(df_limpo['idade'], errors='coerce')
        df_limpo = df_limpo.dropna(subset=['idade'])
        df_limpo = df_limpo[df_limpo['idade'] >= 0]
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos de idade', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Criar faixas etárias conforme a query
        def categorizar_idade(idade):
            if idade <= 17:
                return '0-17'
            elif idade <= 25:
                return '18-25'
            elif idade <= 35:
                return '26-35'
            elif idade <= 50:
                return '36-50'
            elif idade <= 65:
                return '51-65'
            else:
                return '66+'
        
        df_limpo['Faixa_Etaria'] = df_limpo['idade'].apply(categorizar_idade)
        faixa_counts = df_limpo['Faixa_Etaria'].value_counts()
        
        # Ordenar pelas faixas etárias
        ordem_faixas = ['0-17', '18-25', '26-35', '36-50', '51-65', '66+']
        faixa_ordenada = pd.Series(index=ordem_faixas, dtype=int)
        for faixa in ordem_faixas:
            if faixa in faixa_counts.index:
                faixa_ordenada[faixa] = faixa_counts[faixa]
            else:
                faixa_ordenada[faixa] = 0
        
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars = ax.bar(faixa_ordenada.index, faixa_ordenada.values, color=bar_colors[:len(faixa_ordenada)], alpha=0.8)
        ax.set_xlabel('Faixa Etária')
        ax.set_ylabel('Total de Envolvidos')
        ax.set_title('Faixa Etária Mais Envolvida em Acidentes', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')

        # Adicionar valores nas barras
        for i, bar in enumerate(bars):
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2, height + height*0.01, 
                        f'{int(height):,}', ha='center', va='bottom', fontweight='bold', color='white')

        ax.grid(True, alpha=0.3, axis='y')
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_tipos_acidentes_fatais(df):
    """8. Tipos de acidentes mais fatais"""
    try:
        if len(df) == 0 or 'tipo_acidente' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig

        # Agrupar por tipo de acidente
        df_limpo = df.dropna(subset=['tipo_acidente'])
        acidente_stats = df_limpo.groupby('tipo_acidente').agg({
            'mortos': 'sum',
            'tipo_acidente': 'count'
        }).rename(columns={'tipo_acidente': 'Total_Acidentes'})

        acidente_stats['Taxa_Fatalidade'] = (acidente_stats['mortos'] / acidente_stats['Total_Acidentes'] * 100).round(2)

        # Filtrar apenas tipos com pelo menos 10 acidentes para ter estatística relevante
        acidente_stats = acidente_stats[acidente_stats['Total_Acidentes'] >= 10]
        acidente_stats = acidente_stats.sort_values('Taxa_Fatalidade', ascending=False).head(10)

        if len(acidente_stats) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados suficientes para análise', ha='center', va='center', transform=ax.transAxes)
            return fig

        import textwrap
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(acidente_stats.index)}
        bars = ax.barh(range(len(acidente_stats)), acidente_stats['Taxa_Fatalidade'], color=[color_map[cat] for cat in acidente_stats.index], alpha=0.7)
        max_label_len = 30
        ylabels = ["\n".join(textwrap.wrap(str(t), max_label_len, break_long_words=False, replace_whitespace=False)) for t in acidente_stats.index]
        ax.set_yticks(range(len(acidente_stats)))
        ax.set_yticklabels(ylabels, color='white', fontweight='bold', fontsize=11)
        max_lines = max([len(lbl.split('\n')) for lbl in ylabels])
        left_margin = 0.18 + 0.04 * (max_lines-1)
        plt.subplots_adjust(left=min(left_margin, 0.45))
        ax.set_xlabel('Taxa de Fatalidade (%)', color='white')
        ax.set_title('Tipos de Acidentes Mais Fatais (mín. 10 acidentes)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.invert_yaxis()
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        # Adicionar valores e estatísticas
        for i, bar in enumerate(bars):
            width = bar.get_width()
            total_acidentes = acidente_stats.iloc[i]['Total_Acidentes']
            total_mortos = acidente_stats.iloc[i]['mortos']
            ax.text(width + width*0.02, bar.get_y() + bar.get_height()/2, 
                   f'{width:.1f}% ({total_mortos}/{total_acidentes})', 
                   ha='left', va='center', fontweight='bold', color='white')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_comparativo_2023_2024(df):
    """9. Comparativo entre 2023 e 2024"""
    try:
        if len(df) == 0 or 'ano' not in df.columns or 'municipio' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Separar por ano
        df_2023 = df[df['ano'] == 2023]
        df_2024 = df[df['ano'] == 2024]
        if len(df_2023) == 0 and len(df_2024) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados para 2023 e 2024', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Contar acidentes por município em cada ano
        acidentes_2023 = df_2023.groupby('municipio').size() if len(df_2023) > 0 else pd.Series(dtype=int)
        acidentes_2024 = df_2024.groupby('municipio').size() if len(df_2024) > 0 else pd.Series(dtype=int)
        # Combinar dados
        todos_municipios = set(acidentes_2023.index.tolist() + acidentes_2024.index.tolist())
        comparativo = []
        for municipio in todos_municipios:
            total_2023 = acidentes_2023.get(municipio, 0)
            total_2024 = acidentes_2024.get(municipio, 0)
            # Calcular variação percentual
            if total_2023 > 0:
                variacao = ((total_2024 - total_2023) / total_2023) * 100
            elif total_2023 == 0 and total_2024 > 0:
                variacao = (total_2024 / 1) * 100  # Considera base 1 para mostrar crescimento real
            else:
                variacao = 0
            comparativo.append({
                'municipio': municipio,
                'acidentes_2023': total_2023,
                'acidentes_2024': total_2024,
                'variacao_percentual': variacao
            })
        df_comp = pd.DataFrame(comparativo)
        df_comp = df_comp.sort_values('variacao_percentual', ascending=False).head(15)
        if len(df_comp) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados para comparar', ha='center', va='center', transform=ax.transAxes)
            return fig
        fig, ax = plt.subplots(figsize=(12, 6), facecolor='#003366')
        x = range(len(df_comp))
        width = 0.35
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars1 = ax.bar([i - width/2 for i in x], df_comp['acidentes_2023'], width, 
                  label='2023', color=bar_colors[:len(df_comp)], alpha=0.8)
        bars2 = ax.bar([i + width/2 for i in x], df_comp['acidentes_2024'], width, 
                  label='2024', color=bar_colors[:len(df_comp)], alpha=0.8)
        ax.set_xlabel('Municípios', color='white')
        ax.set_ylabel('Número de Acidentes', color='white')
        ax.set_title('Comparativo 2023 vs 2024 - Top 15 Variações', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xticks(x)
        ax.set_xticklabels([m[:15] + '...' if len(m) > 15 else m for m in df_comp['municipio']], rotation=45, ha='right', color='white', fontweight='bold')
        ax.legend()
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        # Adicionar linha de variação percentual
        ax2 = ax.twinx()
        line = ax2.plot(x, df_comp['variacao_percentual'], color='red', marker='o', 
                       linewidth=2, markersize=6, label='Variação %')
        ax2.set_ylabel('Variação Percentual (%)', color='red')
        ax2.tick_params(axis='y', colors='red')
        ax2.axhline(y=0, color='red', linestyle='--', alpha=0.5)
        # Adicionar valores nas barras
        for i, (bar1, bar2) in enumerate(zip(bars1, bars2)):
            height1 = bar1.get_height()
            height2 = bar2.get_height()
            variacao = df_comp.iloc[i]['variacao_percentual']
            if height1 > 0:
                ax.text(bar1.get_x() + bar1.get_width()/2, height1 + max(df_comp['acidentes_2023'])*0.01, 
                       f'{int(height1)}', ha='center', va='bottom', fontsize=9, fontweight='bold', color='white')
            if height2 > 0:
                ax.text(bar2.get_x() + bar2.get_width()/2, height2 + max(df_comp['acidentes_2024'])*0.01, 
                       f'{int(height2)}', ha='center', va='bottom', fontsize=9, fontweight='bold', color='white')
            # Mostrar variação percentual
            ax2.text(i, variacao + (max(df_comp['variacao_percentual']) - min(df_comp['variacao_percentual']))*0.02, 
                    f'{variacao:+.0f}%', ha='center', va='bottom', fontsize=9, 
                    fontweight='bold', color='red')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig
#-----------------------------------------------------------------------------------------------------
def plot_fim_semana_vs_util(df):
    """12. Comparativo entre finais de semana e dias úteis"""
    try:
        if len(df) == 0 or 'data_inversa' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 8))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Criar coluna de tipo de dia
        df_temp = df.copy()
        df_temp['dia_da_semana_num'] = df_temp['data_inversa'].dt.dayofweek  # 0=Segunda, 6=Domingo
        df_temp['tipo_dia'] = df_temp['dia_da_semana_num'].apply(
            lambda x: 'Fim de Semana' if x >= 5 else 'Dia Útil'  # Sábado(5) e Domingo(6)
        )
        # Agrupar por ocorrência única (acidente único por data, horário, local, etc.)
        group_cols = ['data_inversa', 'horario', 'uf', 'br', 'km', 'municipio', 'causa_acidente', 'tipo_acidente', 'classificacao_acidente', 'fase_dia', 'sentido_via', 'condicao_metereologica', 'tipo_pista', 'tracado_via', 'regional', 'delegacia', 'uop']
        group_cols = [col for col in group_cols if col in df_temp.columns]
        acidentes_unicos = df_temp.groupby(group_cols, dropna=False, as_index=False).size()
        # Adicionar tipo_dia para cada ocorrência única
        acidentes_unicos['tipo_dia'] = acidentes_unicos['data_inversa'].dt.dayofweek.apply(lambda x: 'Fim de Semana' if x >= 5 else 'Dia Útil')
        # Contar ocorrências únicas por tipo de dia
        tipo_dia_counts = acidentes_unicos['tipo_dia'].value_counts()
        # Usar número fixo de dias úteis e de fim de semana para 2 anos
        dias_uteis = 5 * 52 * 2  # 5 dias úteis por semana, 52 semanas, 2 anos
        dias_fim_semana = 2 * 52 * 2  # 2 dias de fim de semana por semana, 52 semanas, 2 anos
        # Média diária de acidentes por tipo de dia
        media_dia_util = tipo_dia_counts.get('Dia Útil', 0) / dias_uteis if dias_uteis > 0 else 0
        media_fim_semana = tipo_dia_counts.get('Fim de Semana', 0) / dias_fim_semana if dias_fim_semana > 0 else 0
        tipo_dia_media = pd.Series({'Dia Útil': round(media_dia_util, 2), 'Fim de Semana': round(media_fim_semana, 2)})
        if tipo_dia_media.sum() == 0:
            fig, ax = plt.subplots(figsize=(12, 8))
            ax.text(0.5, 0.5, 'Sem dados válidos', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Gráfico de pizza com labels ajustados
        fig, ax = plt.subplots(figsize=(10, 10), facecolor='#003366')
        colors = ['#d32f2f', '#ff6f00']
        def ajustar_labels_pie(labels):
            labels_ajustados = []
            for label in labels:
                if label == "Dia Útil":
                    labels_ajustados.append("Dia\nÚtil")
                elif label == "Fim de Semana":
                    labels_ajustados.append("Fim de\nSemana")
                else:
                    labels_ajustados.append(label)
            return labels_ajustados
        labels_ajustados = ajustar_labels_pie(tipo_dia_media.index)
        wedges, texts, autotexts = ax.pie(
            tipo_dia_media.values,
            labels=labels_ajustados,
            autopct=lambda pct: f'{pct:.1f}%',
            colors=colors,
            startangle=90,
            labeldistance=1.1,
            pctdistance=0.7,
            normalize=True,
            textprops={'color': 'white', 'weight': 'bold', 'fontsize': 16}
        )
        # Ajustar posição dos percentuais para ficarem abaixo das labels específicas
        for i, (autotext, label) in enumerate(zip(autotexts, labels_ajustados)):
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(18)
            ang = (wedges[i].theta2 + wedges[i].theta1) / 2.0
            ang_rad = ang * 3.14159 / 180.0
            if label.replace('\n', ' ') == "Dia Útil":
                x = 0.65 * np.cos(ang_rad) - 0.10  # desloca mais para a esquerda no eixo X
                y = 0.65 * np.sin(ang_rad) + 0.10  # desloca mais para baixo no eixo Y
            elif label.replace('\n', ' ') == "Fim de Semana":
                x = 0.68 * np.cos(ang_rad) + 0.10  # desloca mais para a direita no eixo X
                y = 0.68 * np.sin(ang_rad) - 0.10  # desloca mais para cima no eixo Y
            else:
                x = 0.65 * np.cos(ang_rad)
                y = 0.65 * np.sin(ang_rad)
            autotext.set_position((x, y))
        # Adicionar labels internos personalizados para cada fatia (acidentes/dia)
        for i, (wedge, valor) in enumerate(zip(wedges, tipo_dia_media.values)):
            ang = (wedge.theta2 + wedge.theta1) / 2.0
            ang_rad = ang * 3.14159 / 180.0
            # Ajuste individual para cada grupo
            if labels_ajustados[i].replace('\n', ' ') == "Dia Útil":
                x = 0.55 * np.cos(ang_rad)  # ajuste de raio para "Dia Útil"
                y = 0.55 * np.sin(ang_rad) - 0.05  # ajuste vertical para "Dia Útil"
            elif labels_ajustados[i].replace('\n', ' ') == "Fim de Semana":
                x = 0.60 * np.cos(ang_rad)  # ajuste de raio para "Fim de Semana"
                y = 0.60 * np.sin(ang_rad) + 0.04  # ajuste vertical para "Fim de Semana"
            else:
                x = 0.55 * np.cos(ang_rad)
                y = 0.55 * np.sin(ang_rad)
            ax.text(x, y, f'{valor:.2f} acidentes/dia', ha='center', va='center', color='white', fontsize=16, fontweight='bold')
        for i, text in enumerate(texts):
            text.set_color('white')
            text.set_fontweight('bold')
            text.set_fontsize(16)
        ax.set_title('Média de Acidentes por Dia: Fins de Semana vs Dias Úteis', fontsize=16, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig
#-----------------------------------------------------------------------------------------------------
def plot_estacoes_tipo_pista(df):
    """13. Acidentes por estação e tipo de pista"""
    try:
        if len(df) == 0 or 'data_inversa' not in df.columns or 'tipo_pista' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Criar coluna de estação
        def definir_estacao(mes):
            if mes in [12, 1, 2]:
                return 'Verão'
            elif mes in [3, 4, 5]:
                return 'Outono'
            elif mes in [6, 7, 8]:
                return 'Inverno'
            else:  # [9, 10, 11]
                return 'Primavera'
        df_temp = df.copy()
        df_temp['mes'] = df_temp['data_inversa'].dt.month
        df_temp['estacao'] = df_temp['mes'].apply(definir_estacao)
        # Filtrar tipos de pista mais comuns para não poluir o gráfico
        top_pistas = df_temp['tipo_pista'].value_counts().head(6).index
        df_filtrado = df_temp[df_temp['tipo_pista'].isin(top_pistas)]
        if len(df_filtrado) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos após filtros', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Criar contagem agrupada
        contagem = df_filtrado.groupby(['estacao', 'tipo_pista']).size().reset_index(name='Total')
        contagem_pivot = contagem.pivot(index='estacao', columns='tipo_pista', values='Total').fillna(0)
        # Ordenar estações
        ordem_estacoes = ['Verão', 'Outono', 'Inverno', 'Primavera']
        estacoes_existentes = [est for est in ordem_estacoes if est in contagem_pivot.index]
        if estacoes_existentes:
            contagem_pivot = contagem_pivot.reindex(estacoes_existentes)
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(contagem_pivot.columns)}
        contagem_pivot.plot(kind='bar', ax=ax, width=0.8, color=[color_map[cat] for cat in contagem_pivot.columns])
        ax.set_title('Acidentes por Estação do Ano e Tipo de Pista (Top 6 Tipos)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xlabel('Estação do Ano', fontsize=14, color='white')
        ax.set_ylabel('Número de Acidentes', fontsize=14, color='white')
        leg = ax.legend(title='Tipo de Pista', bbox_to_anchor=(1.05, 1), loc='upper left', labelcolor='black')
        # Forçar cor preta para todos os textos da legenda
        for text in leg.get_texts():
            text.set_color('black')
        if leg.get_title() is not None:
            leg.get_title().set_color('black')
        ax.tick_params(axis='x', rotation=45, colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_taxa_mortalidade_municipio(df):
    """14. Taxa de mortalidade por município (mínimo 50 acidentes)"""
    try:
        if len(df) == 0 or 'municipio' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Agrupar por município
        municipio_stats = df.groupby('municipio').agg({
            'mortos': 'sum',
            'municipio': 'count'
        }).rename(columns={'municipio': 'Total_Acidentes'})
        # Filtrar municípios com pelo menos 50 acidentes
        municipio_stats = municipio_stats[municipio_stats['Total_Acidentes'] >= 50]
        if len(municipio_stats) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Nenhum município com 50+ acidentes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Calcular taxa de mortalidade
        municipio_stats['Taxa_Mortalidade'] = (municipio_stats['mortos'] / municipio_stats['Total_Acidentes'] * 100).round(2)
        municipio_stats = municipio_stats.sort_values('Taxa_Mortalidade', ascending=False).head(15)
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bars = ax.barh(range(len(municipio_stats)), municipio_stats['Taxa_Mortalidade'], 
                      color='darkred', alpha=0.7)
        ax.set_yticks(range(len(municipio_stats)))
        ax.set_yticklabels(municipio_stats.index, color='white', fontweight='bold')
        ax.set_xlabel('Taxa de Mortalidade (%)', color='white')
        ax.set_title('Taxa de Mortalidade por Município (mín. 50 acidentes)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        ax.invert_yaxis()
        # Adicionar valores e estatísticas
        for i, bar in enumerate(bars):
            width = bar.get_width()
            total_acidentes = municipio_stats.iloc[i]['Total_Acidentes']
            total_mortos = municipio_stats.iloc[i]['mortos']
            ax.text(width + width*0.02, bar.get_y() + bar.get_height()/2, 
                    f'{width:.1f}% ({total_mortos}/{total_acidentes})', 
                    ha='left', va='center', fontweight='bold', color='white')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_brs_acidentes(df):
    """17. BRs com maior número de acidentes"""
    try:
        if len(df) == 0 or 'br' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Agrupar por BR
        br_stats = df.groupby('br').agg({
            'br': 'count',
            'mortos': 'sum'
        }).rename(columns={'br': 'Total_Acidentes'})
        br_stats = br_stats.sort_values('Total_Acidentes', ascending=False).head(15)
        if len(br_stats) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos', ha='center', va='center', transform=ax.transAxes)
            return fig
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4), facecolor='#003366')
        # Gráfico 1: Total de acidentes
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        bars1 = ax1.bar(range(len(br_stats)), br_stats['Total_Acidentes'], 
                   color=bar_colors[:len(br_stats)], alpha=0.8)
        ax1.set_xticks(range(len(br_stats)))
        ax1.set_xticklabels([f'BR-{br}' for br in br_stats.index], rotation=45, ha='right')
        ax1.set_ylabel('Total de Acidentes')
        ax1.set_title('BRs com Mais Acidentes', fontweight='bold', color='white')
        ax1.set_facecolor('#003366')
        ax1.xaxis.label.set_color('white')
        ax1.yaxis.label.set_color('white')
        ax1.tick_params(axis='x', colors='white')
        ax1.tick_params(axis='y', colors='white')
        for label in ax1.get_yticklabels() + ax1.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        for i, bar in enumerate(bars1):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2, height + height*0.01, 
                     f'{int(height):,}', ha='center', va='bottom', fontweight='bold', color='white')
        # Gráfico 2: Total de mortos
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {br: bar_colors[i % len(bar_colors)] for i, br in enumerate(br_stats.index)}
        bars2 = ax2.bar(range(len(br_stats)), br_stats['mortos'], 
                   color=[color_map[br] for br in br_stats.index], alpha=0.8)
        ax2.set_xticks(range(len(br_stats)))
        ax2.set_xticklabels([f'BR-{br}' for br in br_stats.index], rotation=45, ha='right')
        ax2.set_ylabel('Total de Mortos')
        ax2.set_title('BRs com Mais Mortes', fontweight='bold', color='white')
        ax2.set_facecolor('#003366')
        ax2.xaxis.label.set_color('white')
        ax2.yaxis.label.set_color('white')
        ax2.tick_params(axis='x', colors='white')
        ax2.tick_params(axis='y', colors='white')
        for label in ax2.get_yticklabels() + ax2.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        for i, bar in enumerate(bars2):
            height = bar.get_height()
            if height > 0:
                ax2.text(bar.get_x() + bar.get_width()/2, height + height*0.01, 
                         f'{int(height)}', ha='center', va='bottom', fontweight='bold', color='white')
        plt.suptitle('Análise das Rodovias Federais (BRs) - Top 15', fontsize=18, fontweight='bold', y=1.02, color='white')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_veiculos_fatais(df):
    """20. Tipos de veículos mais comuns em acidentes fatais"""
    try:
        if len(df) == 0 or 'tipo_veiculo' not in df.columns or 'mortos' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Agrupar por tipo de veículo
        veiculo_stats = df.groupby('tipo_veiculo').agg({
            'tipo_veiculo': 'count',
            'mortos': 'sum'
        }).rename(columns={'tipo_veiculo': 'Total_Acidentes'})
        # Filtrar apenas veículos com pelo menos 20 acidentes e calcular taxa de fatalidade
        veiculo_stats = veiculo_stats[veiculo_stats['Total_Acidentes'] >= 20]
        veiculo_stats['Taxa_Fatalidade'] = (veiculo_stats['mortos'] / veiculo_stats['Total_Acidentes'] * 100).round(2)
        veiculo_stats = veiculo_stats.sort_values('Taxa_Fatalidade', ascending=False).head(12)
        if len(veiculo_stats) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados suficientes (mín. 20 acidentes)', ha='center', va='center', transform=ax.transAxes)
            return fig
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        bar_colors = ['#1976d2', '#ff6f00', '#d32f2f', '#32a852', '#FFD700', '#3a333d', '#0066cc', '#009900', '#cc0000', '#3a333d']
        color_map = {cat: bar_colors[i % len(bar_colors)] for i, cat in enumerate(veiculo_stats.index)}
        bars = ax.barh(range(len(veiculo_stats)), veiculo_stats['Taxa_Fatalidade'], 
                  color=[color_map[cat] for cat in veiculo_stats.index], alpha=0.7)
        ax.set_yticks(range(len(veiculo_stats)))
        ax.set_yticklabels([v[:25] + '...' if len(v) > 25 else v for v in veiculo_stats.index], color='white', fontweight='bold')
        ax.set_xlabel('Taxa de Fatalidade (%)', color='white')
        ax.set_title('Taxa de Fatalidade por Tipo de Veículo (mín. 20 acidentes)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        ax.tick_params(axis='x', colors='white')
        ax.tick_params(axis='y', colors='white')
        ax.invert_yaxis()
        # Adicionar valores
        for i, bar in enumerate(bars):
            width = bar.get_width()
            total_acidentes = veiculo_stats.iloc[i]['Total_Acidentes']
            total_mortos = veiculo_stats.iloc[i]['mortos']
            ax.text(width + width*0.02, bar.get_y() + bar.get_height()/2, 
                    f'{width:.1f}% ({total_mortos}/{total_acidentes})', 
                    ha='left', va='center', fontweight='bold', color='white')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_sexo_tipo_envolvido(df):
    """21. Distribuição por sexo e tipo de envolvido"""
    try:
        if len(df) == 0 or 'tipo_envolvido' not in df.columns or 'sexo' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Limpar dados
        df_limpo = df.dropna(subset=['tipo_envolvido', 'sexo'])
        df_limpo = df_limpo[
            (df_limpo['sexo'].isin(['Masculino', 'Feminino', 'M', 'F'])) &
            (df_limpo['tipo_envolvido'] != '')
        ]
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos após limpeza', ha='center', va='center', transform=ax.transAxes)
            return fig
        # Padronizar sexo
        df_limpo['sexo'] = df_limpo['sexo'].replace({'M': 'Masculino', 'F': 'Feminino'})
        # Pegar top tipos de envolvidos
        top_tipos = df_limpo['tipo_envolvido'].value_counts().head(8).index
        df_filtrado = df_limpo[df_limpo['tipo_envolvido'].isin(top_tipos)]
        # Criar contagem agrupada
        contagem = df_filtrado.groupby(['tipo_envolvido', 'sexo']).size().reset_index(name='Total')
        contagem_pivot = contagem.pivot(index='tipo_envolvido', columns='sexo', values='Total').fillna(0)
        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        contagem_pivot.plot(kind='bar', ax=ax, width=0.8, color=['#ff69b4', '#4169e1'])
        ax.set_title('Distribuição por Sexo e Tipo de Envolvido (Top 8)', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xlabel('Tipo de Envolvido', fontsize=14, color='white')
        ax.set_ylabel('Número de Pessoas', fontsize=14, color='white')
        leg = ax.legend(title='Sexo', labelcolor='black')
        # Forçar cor preta para todos os textos da legenda
        for text in leg.get_texts():
            text.set_color('black')
        if leg.get_title() is not None:
            leg.get_title().set_color('black')
        ax.tick_params(axis='x', rotation=45, colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

def plot_causas_fase_dia(df):
    """23. Causas de acidente por período do dia"""
    try:
        if len(df) == 0 or 'fase_dia' not in df.columns or 'causa_acidente' not in df.columns:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Dados insuficientes', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Limpar dados
        df_limpo = df.dropna(subset=['fase_dia', 'causa_acidente'])
        
        if len(df_limpo) == 0:
            fig, ax = plt.subplots(figsize=(12, 4))
            ax.text(0.5, 0.5, 'Sem dados válidos', ha='center', va='center', transform=ax.transAxes)
            return fig
        
        # Pegar top 6 causas para cada fase do dia
        causas_por_fase = {}
        for fase in df_limpo['fase_dia'].unique():
            top_causas = df_limpo[df_limpo['fase_dia'] == fase]['causa_acidente'].value_counts().head(6).index
            causas_por_fase[fase] = set(top_causas)
        
        # Unir todas as causas tops
        todas_causas_top = set()
        for causas in causas_por_fase.values():
            todas_causas_top.update(causas)
        
        # Filtrar apenas as causas top
        df_filtrado = df_limpo[df_limpo['causa_acidente'].isin(todas_causas_top)]
        
        # Criar contagem agrupada
        contagem = df_filtrado.groupby(['fase_dia', 'causa_acidente']).size().reset_index(name='Total')
        contagem_pivot = contagem.pivot(index='fase_dia', columns='causa_acidente', values='Total').fillna(0)
        
        # Pegar apenas as top 8 causas globais para não poluir
        top_causas_global = df_filtrado['causa_acidente'].value_counts().head(8).index
        contagem_pivot = contagem_pivot[top_causas_global]

        fig, ax = plt.subplots(figsize=(12, 4), facecolor='#003366')
        contagem_pivot.plot(kind='bar', ax=ax, width=0.8, colormap='tab20')
        ax.set_title('Principais Causas de Acidente por Fase do Dia', fontsize=18, fontweight='bold', pad=20, color='white')
        ax.set_xlabel('Fase do Dia', fontsize=14, color='white')
        ax.set_ylabel('Número de Acidentes', fontsize=14, color='white')
        leg = ax.legend(title='Causa do Acidente', bbox_to_anchor=(1.05, 1), loc='upper left', labelcolor='black')
        # Forçar cor preta para todos os textos da legenda
        for text in leg.get_texts():
            text.set_color('black')
        if leg.get_title() is not None:
            leg.get_title().set_color('black')
        ax.tick_params(axis='x', rotation=45, colors='white')
        ax.tick_params(axis='y', colors='white')
        for label in ax.get_yticklabels() + ax.get_xticklabels():
            label.set_color('white')
            label.set_fontweight('bold')
        ax.set_facecolor('#003366')
        fig.patch.set_facecolor('#003366')
        plt.tight_layout()
        return fig
        
    except Exception as e:
        fig, ax = plt.subplots(figsize=(12, 4))
        ax.text(0.5, 0.5, f'Erro: {str(e)}', ha='center', va='center', transform=ax.transAxes)
        return fig

# ===== APLICAÇÃO PRINCIPAL =====

def main():
    # Header principal com estilo PRF inspirado na imagem
    st.markdown("""
    <div class="main-header">
        <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 2.5rem;">
            <div style="text-align: center; flex-grow: 1;">
                <h1 style="margin: 0; font-size: 2rem; letter-spacing: 2px;">PRF PARANÁ - DELEGACIA 03</h1>
                <h1 style="margin: 0; font-size: 2rem; letter-spacing: 2px;">Sistema Interativo de Análise - Dados 2023/2024</h1>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Carregar dados
    df_original = load_data_from_db()
    
    if df_original is None:
        st.error("Não foi possível carregar os dados. Verifique a configuração do banco.")
        st.stop()
    
    # Construir filtros na sidebar
    filters = build_sidebar_filters(df_original)
    
    # Aplicar filtros
    df_filtered = apply_filters(df_original, filters)
    
    # Verificar se há dados após filtros
    if len(df_filtered) == 0:
        st.warning("Nenhum dado encontrado com os filtros aplicados. Tente ajustar os critérios.")
        return

    
    # KPIs principais
    create_kpis(df_filtered)
    
    # Separador visual inspirado na sinalização rodoviária
    st.markdown("""
    <div style="
        display: flex; 
        align-items: center; 
        justify-content: center; 
        margin: 2rem 0; 
        gap: 1rem;
    ">
        <div style="flex: 1; height: 3px; background: linear-gradient(90deg, transparent, #FFD700, #FF8C00, #FFD700, transparent); border-radius: 2px;"></div>
        <div style="display: flex; gap: 0.5rem; align-items: center;">
            <span style="color: #003366; font-weight: bold; font-size: 0.9rem;">ANÁLISE DE DADOS</span>
        </div>
        <div style="flex: 1; height: 3px; background: linear-gradient(90deg, transparent, #FFD700, #FF8C00, #FFD700, transparent); border-radius: 2px;"></div>
    </div>
    """, unsafe_allow_html=True)
    
    # ===== SEÇÃO 1: ANÁLISES BÁSICAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4); 
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES PRINCIPAIS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # ...gráficos de pizza removidos a pedido do usuário...
    
    # GRÁFICO 3: Linha – Evolução Temporal dos Acidentes (plot_time_series)
    st.subheader("Evolução Temporal dos Acidentes")
    if len(df_filtered) > 0:
        fig3 = plot_time_series(df_filtered)
        st.pyplot(fig3)
    
    # GRÁFICO 4: Heatmap – Acidentes por Hora e Dia da Semana (plot_heatmap_horas_dias)
    st.subheader("Mapa de Calor: Acidentes por Hora e Dia da Semana")
    if len(df_filtered) > 0:
        fig_heatmap = plot_heatmap_horas_dias(df_filtered)
        st.pyplot(fig_heatmap)
    
    # ===== SEÇÃO 2: ANÁLISES TEMPORAIS AVANÇADAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES TEMPORAIS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 5: Barras – Acidentes por Dia da Semana x Fase do Dia (plot_acidentes_fase_dia)
    st.subheader("Acidentes: Dia da Semana x Fase do Dia")
    fig_fase = plot_acidentes_fase_dia(df_filtered)
    st.pyplot(fig_fase)

    # GRÁFICO 6: Barras – Distribuição Horária dos Acidentes (plot_distribuicao_horaria)
    st.subheader("Distribuição Horária dos Acidentes")
    fig_horaria = plot_distribuicao_horaria(df_filtered)
    st.pyplot(fig_horaria)
    
    # GRÁFICO 7: Barras – Horários Mais Fatais (plot_horarios_fatais)
    st.subheader("Horários Mais Fatais")
    fig_fatais = plot_horarios_fatais(df_filtered)
    st.pyplot(fig_fatais)
    
    # ===== SEÇÃO 3: ANÁLISES GEOGRÁFICAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES GEOGRÁFICAS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 8: Barras – Top Municípios com Mais Mortes (plot_top_municipios_mortes)
    st.subheader("Top Municípios com Mais Mortes")
    fig_municipios_mortes = plot_top_municipios_mortes(df_filtered)
    st.pyplot(fig_municipios_mortes)

    # GRÁFICO 9: Barras – Municípios com Mais Acidentes (plot_bar_chart)
    st.subheader("Municípios com Mais Acidentes")
    municipio_counts = df_filtered['municipio'].value_counts().head(15)
    if len(municipio_counts) > 0:
        fig5 = plot_bar_chart(municipio_counts, 'Top 15 Municípios')
        st.pyplot(fig5)
    else:
        st.warning("Sem dados para este gráfico")
    
    # GRÁFICO 10: Barras + Linha – Comparativo 2023 vs 2024 por Municípios (plot_comparativo_2023_2024)
    st.subheader("Comparativo 2023 vs 2024 por Municípios")
    fig_comparativo = plot_comparativo_2023_2024(df_filtered)
    st.pyplot(fig_comparativo)
    
    # ===== SEÇÃO 4: ANÁLISES DE GRAVIDADE =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES DE MORTALIDADE</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 11: Duplo – Mortes e Taxa por Tipo de Pista (plot_tipos_pista_mortos)
    st.subheader("Mortalidade por Tipo de Pista")
    fig_pista_mortos = plot_tipos_pista_mortos(df_filtered)
    st.pyplot(fig_pista_mortos)

    # GRÁFICO 12: Barras – Tipos de Acidentes Mais Fatais (plot_tipos_acidentes_fatais)
    st.subheader("Tipos de Acidentes Mais Fatais")
    fig_acidentes_fatais = plot_tipos_acidentes_fatais(df_filtered)
    st.pyplot(fig_acidentes_fatais)
    
    # ===== SEÇÃO 5: ANÁLISES DEMOGRÁFICAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES DEMOGRÁFICAS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 13: Barras – Envolvimento por Faixa Etária (plot_faixa_etaria)
    st.subheader("Envolvimento por Faixa Etária")
    fig_faixa_etaria = plot_faixa_etaria(df_filtered)
    st.pyplot(fig_faixa_etaria)

    # GRÁFICO 14: Barras – Tipos de Veículos Mais Envolvidos (plot_bar_chart)
    st.subheader("Tipos de Veículos Mais Envolvidos")
    veiculo_counts = df_filtered['tipo_veiculo'].value_counts().head(10)
    if len(veiculo_counts) > 0:
        fig6 = plot_bar_chart(veiculo_counts, 'Top 10 Tipos de Veículos')
        st.pyplot(fig6)
    else:
        st.warning("Sem dados para este gráfico")
    
    # ===== SEÇÃO 6: ANÁLISES AMBIENTAIS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES AMBIENTAIS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 15: Barras – Condição Meteorológica vs Tipo de Acidente (plot_condicao_meteo_tipo_acidente)
    st.subheader("Condição Meteorológica vs Tipo de Acidente")
    fig_meteo = plot_condicao_meteo_tipo_acidente(df_filtered)
    st.pyplot(fig_meteo)
    
    # GRÁFICO 16: Barras – Principais Causas de Acidentes (plot_bar_chart)
    st.subheader("Principais Causas de Acidentes")
    causa_counts = df_filtered['causa_acidente'].value_counts().head(10)
    if len(causa_counts) > 0:
        # Truncar nomes longos
        causa_counts.index = [c[:30] + '...' if len(c) > 30 else c for c in causa_counts.index]
        fig4 = plot_bar_chart(causa_counts, 'Top 10 Causas de Acidentes')
        st.pyplot(fig4)
    else:
        st.warning("Sem dados para este gráfico")

    # ...gráfico de barras 'Acidentes por Dia da Semana' removido a pedido do usuário...
    
    # ===== SEÇÃO 7: ANÁLISES ESTATÍSTICAS AVANÇADAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);"> ANÁLISES ESTATÍSTICAS AVANÇADAS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 18: Pizza – Fins de Semana vs Dias Úteis (plot_fim_semana_vs_util)
    st.subheader("Fins de Semana vs Dias Úteis")
    fig_fim_semana = plot_fim_semana_vs_util(df_filtered)
    st.pyplot(fig_fim_semana)

    # ...gráfico 'Taxa de Mortalidade por Município' removido a pedido do usuário...
    
    # GRÁFICO 20: Barras – Acidentes por Estação do Ano e Tipo de Pista (plot_estacoes_tipo_pista)
    st.subheader("Acidentes por Estação do Ano e Tipo de Pista")
    fig_estacoes = plot_estacoes_tipo_pista(df_filtered)
    st.pyplot(fig_estacoes)
    
    # ===== SEÇÃO 8: ANÁLISES RODOVIÁRIAS =====
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #003366 0%, #0066cc 100%); border: 2px solid rgba(255, 255, 0, 0.4);
                border-radius: 15px; margin: 2rem 0;">
        <h2 style="color: white; margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">ANÁLISES RODOVIÁRIAS</h2>
    </div>
    """, unsafe_allow_html=True)
    
    # GRÁFICO 21: Duplo – BRs com Mais Acidentes e Mais Mortes (plot_brs_acidentes)
    st.subheader("Rodovias Federais (BRs) - Análise Completa")
    fig_brs = plot_brs_acidentes(df_filtered)
    st.pyplot(fig_brs)
    
    # GRÁFICO 22: Barras – Veículos com Maior Taxa de Fatalidade (plot_veiculos_fatais)
    st.subheader("Veículos: Taxa de Fatalidade")
    fig_veiculos_fatais = plot_veiculos_fatais(df_filtered)
    st.pyplot(fig_veiculos_fatais)

    # GRÁFICO 23: Barras – Perfil dos Envolvidos por Sexo (plot_sexo_tipo_envolvido)
    st.subheader("Perfil dos Envolvidos por Sexo")
    fig_sexo_envolvido = plot_sexo_tipo_envolvido(df_filtered)
    st.pyplot(fig_sexo_envolvido)
    
    # GRÁFICO 24: Barras – Causas de Acidente por Fase do Dia (plot_causas_fase_dia)
    st.subheader("Causas de Acidente por Fase do Dia")
    fig_causas_fase = plot_causas_fase_dia(df_filtered)
    st.pyplot(fig_causas_fase)
    

    # Tabela de dados detalhados
    st.markdown("---")
    st.subheader("Dados Detalhados")

    # Estilização customizada para a tabela de dados detalhados
    st.markdown("""
    <style>
    .custom-table-container {
        max-height: 400px;
        overflow-y: auto;
        border: 2px solid #FFD700;
        border-radius: 10px;
        background: linear-gradient(90deg, #003366 0%, #0066cc 100%);
        margin-bottom: 1rem;
        box-shadow: 0 4px 16px rgba(0,51,102,0.15);
    }
    .custom-table-container table {
        width: 100%;
        border-collapse: collapse;
        color: white;
        font-size: 1rem;
    }
    .custom-table-container th, .custom-table-container td {
        padding: 8px;
        border: 1px solid #FFD700;
        text-align: left;
    }
    .custom-table-container thead tr {
        background-color: #003366;
        color: #FFD700;
        position: sticky;
        top: 0;
        z-index: 2;
    }
    .custom-table-container tbody tr:nth-child(even) {
        background-color: rgba(0, 102, 204, 0.15);
    }
    .custom-table-container tbody tr:hover {
        background-color: #FFD700;
        color: #003366;
        transition: background 0.2s, color 0.2s;
    }
    </style>
    """, unsafe_allow_html=True)

    with st.expander("Ver dados em tabela (primeiros 2000 registros)", expanded=False):
        if len(df_filtered) > 0:
            colunas_exibir = [
                'data_inversa', 'municipio', 'br', 'km', 'uf', 'regional', 'uop',
                'causa_acidente', 'tipo_acidente', 'classificacao_acidente', 'gravidade_acidente',
                'fase_dia', 'condicao_metereologica', 'tipo_pista', 'tracado_via',
                'tipo_veiculo', 'marca', 'ano_fabricacao_veiculo',
                'tipo_envolvido', 'estado_fisico', 'idade', 'sexo',
                'mortos', 'feridos_graves', 'feridos_leves', 'ilesos'
            ]
            
            # Verificar quais colunas existem no DataFrame
            colunas_existentes = [col for col in colunas_exibir if col in df_filtered.columns]
            
            if colunas_existentes:
                df_exibir = df_filtered[colunas_existentes].head(2000).copy()
                
                # Formatar data apenas se a coluna existir
                if 'data_inversa' in df_exibir.columns:
                    df_exibir['data_inversa'] = df_exibir['data_inversa'].dt.strftime('%d/%m/%Y')
                
                # Exibir apenas os primeiros 50 registros para evitar problemas de performance
                df_exibir_limited = df_exibir.head(50)
                st.write(f"**Mostrando {len(df_exibir_limited)} de {len(df_exibir)} registros**")
                
                # Criar HTML para exibir os dados sem usar pyarrow
                html_table = "<div class='custom-table-container'>"
                html_table += "<table>"
                
                # Cabeçalhos
                html_table += "<thead><tr>"
                for col in df_exibir_limited.columns:
                    html_table += f"<th>{col}</th>"
                html_table += "</tr></thead>"
                
                # Dados
                html_table += "<tbody>"
                for _, row in df_exibir_limited.iterrows():
                    html_table += "<tr>"
                    for value in row:
                        html_table += f"<td>{value}</td>"
                    html_table += "</tr>"
                html_table += "</tbody></table></div>"
                
                st.markdown(html_table, unsafe_allow_html=True)
            else:
                st.warning("Colunas necessárias não encontradas nos dados.")
        else:
            st.warning("Nenhum dado disponível para exibir na tabela.")
        
        # Opção de download
        if len(df_filtered) > 0:
            csv = df_filtered.to_csv(index=False)
            st.download_button(
                label="Baixar dados filtrados (CSV)",
                data=csv,
                file_name=f"acidentes_prf_filtrados_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                mime="text/csv"
            )

if __name__ == "__main__":
    main()