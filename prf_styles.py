"""
Melhorias adicionais para o Dashboard PRF
"""

import streamlit as st

def add_prf_footer():
    """Adicionar rodapé estilizado com tema PRF"""
    st.markdown("""
    <div style="
        margin-top: 3rem; 
        padding: 2rem; 
        background: linear-gradient(135deg, rgba(0, 17, 34, 0.9) 0%, rgba(0, 51, 102, 0.8) 100%); 
        border-radius: 15px; 
        text-align: center; 
        color: white;
        box-shadow: 0 8px 32px rgba(0, 51, 102, 0.3);
    ">
        <div style="display: flex; justify-content: center; align-items: center; gap: 2rem; margin-bottom: 1rem;">
            <div style="font-size: 2rem;">🚔</div>
            <h3 style="margin: 0; text-shadow: 2px 2px 4px rgba(0,0,0,0.7);">Polícia Rodoviária Federal</h3>
            <div style="font-size: 2rem;">⚖️</div>
        </div>
        <p style="opacity: 0.9; margin: 0;">Segurança nas Rodovias Federais do Paraná</p>
        <p style="font-size: 0.9rem; opacity: 0.7; margin-top: 1rem;">Dashboard desenvolvido para análise de dados de acidentes - TCC 2025</p>
    </div>
    """, unsafe_allow_html=True)

def add_prf_sidebar_badge():
    """Adicionar badge da PRF no sidebar"""
    st.sidebar.markdown("""
    <div style="
        margin-top: 2rem; 
        padding: 1rem; 
        background: linear-gradient(135deg, rgba(255, 204, 0, 0.2) 0%, rgba(255, 255, 255, 0.1) 100%); 
        border-radius: 10px; 
        text-align: center;
        border: 2px solid rgba(255, 204, 0, 0.5);
    ">
        <div style="font-size: 2rem; margin-bottom: 0.5rem;">🚔</div>
        <p style="color: white; margin: 0; font-weight: bold; text-shadow: 1px 1px 2px rgba(0,0,0,0.7);">PRF</p>
        <p style="color: rgba(255,255,255,0.8); margin: 0; font-size: 0.8rem;">Paraná</p>
    </div>
    """, unsafe_allow_html=True)

def style_metric_cards():
    """Estilos adicionais para cards de métricas"""
    return """
    <style>
        .metric-card {
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(240, 248, 255, 0.9) 100%);
            border-radius: 15px;
            padding: 1.5rem;
            margin: 1rem 0;
            box-shadow: 0 8px 32px rgba(0, 51, 102, 0.15);
            border-left: 5px solid;
            backdrop-filter: blur(10px);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }
        
        .metric-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 40px rgba(0, 51, 102, 0.25);
        }
        
        .metric-acidentes { border-left-color: #0066cc; }
        .metric-mortos { border-left-color: #cc0000; }
        .metric-feridos { border-left-color: #ff6600; }
        .metric-ilesos { border-left-color: #009900; }
        
        .plot-container {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 1.5rem;
            margin: 1rem 0;
            box-shadow: 0 8px 32px rgba(0, 51, 102, 0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(0, 102, 204, 0.2);
        }
    </style>
    """