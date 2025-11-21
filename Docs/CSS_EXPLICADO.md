# 🎨 GUIA COMPLETO DO CSS - Dashboard PRF

## 📋 **Resumo das Seções CSS**

### 🎯 **1. VARIÁVEIS CSS (Linhas ~65-75)**
```css
:root {
    --primary-color: #003366;    /* 🔵 Azul escuro PRF */
    --secondary-color: #0066cc;  /* 🔵 Azul médio */
    --accent-color: #FFD700;     /* 🟡 Dourado oficial */
    --danger-color: #cc0000;     /* 🔴 Vermelho alertas */
    --success-color: #009900;    /* 🟢 Verde sucessos */
}
```
**📝 O que faz:** Define as cores principais. **Mude aqui para alterar todo o tema!**

---

### 🖼️ **2. BACKGROUND PRINCIPAL (Linhas ~77-95)**
```css
.main .block-container { ... }
```
**📝 O que faz:** 
- Controla a **área principal** onde ficam gráficos e métricas
- **Fundo branco translúcido** com efeito de desfoque
- **Bordas arredondadas** e sombras azuladas
- **Borda dourada** característica da PRF

---

### 🛣️ **3. EFEITOS VISUAIS DA RODOVIA (Linhas ~97-130)**
```css
.stApp::before { ... }
```
**📝 O que faz:**
- Cria **efeitos sobre a imagem de fundo**
- Simula **perspectiva da rodovia** com gradientes cinza
- Adiciona **linhas divisórias amarelas** sutis
- **Não interfere nos cliques** (pointer-events: none)

---

### 🚔 **4. EMBLEMA FLUTUANTE PRF (Linhas ~132-165)**
```css
.stApp::after { ... }
@keyframes pulse { ... }
```
**📝 O que faz:**
- **Badge oficial PRF** no canto superior direito
- **Fundo gradiente azul** com texto dourado
- **Animação de pulsação** sutil (pulse)
- **Sempre visível** (z-index: 1000)

---

### 📋 **5. SIDEBAR - UNIFORME PRF (Linhas ~167-185)**
```css
.css-1d391kg { ... }
```
**📝 O que faz:**
- **Barra lateral** com cores do uniforme PRF
- **Gradiente azul vertical** (escuro → claro)
- **Textura sutil** que lembra tecido
- **Borda dourada** na direita

---

### 📊 **6. MÉTRICAS/KPIS (Linhas ~213-235)**
```css
.metric-container { ... }
```
**📝 O que faz:**
- **Cartões das métricas** (acidentes, mortos, etc.)
- **Fundo branco translúcido** com padrão de sinalização
- **Sombras múltiplas** para profundidade
- **Efeito hover** com movimento

---

### 🎨 **7. MÉTRICAS COLORIDAS (Linhas ~567-600)**
```css
[data-testid="metric-container"]:nth-child(1) { ... }
```
**📝 O que faz:**
- **1ª Métrica:** Azul (Total acidentes)
- **2ª Métrica:** Vermelho (Mortes)
- **3ª Métrica:** Laranja (Feridos)  
- **4ª Métrica:** Verde (Ilesos)

---

### 🔘 **8. BOTÕES DINÂMICOS (Linhas ~640-665)**
```css
.stButton > button { ... }
.stButton > button:hover { ... }
```
**📝 O que faz:**
- **Botões com gradiente** azul PRF
- **Hover effect:** Fica dourado e sobe
- **Bordas arredondadas** e sombras

---

### 📱 **9. RESPONSIVIDADE (Linhas ~667-680)**
```css
@media (max-width: 768px) { ... }
```
**📝 O que faz:**
- **Adaptação para mobile** (telas < 768px)
- **Menos espaçamento** nos containers
- **Emblema PRF menor** e reposicionado

---

## 🔧 **COMO PERSONALIZAR**

### ✏️ **Mudar Cores Rapidamente:**
```python
# No início do CSS (linha ~70), mude:
--primary-color: #YOUR_COLOR;    # Sua cor principal
--accent-color: #YOUR_ACCENT;    # Sua cor de destaque
```

### 🖼️ **Ajustar Transparência do Fundo:**
```python
# Linha ~85, mude o valor:
--bg-overlay: rgba(255, 255, 255, 0.95);  # 0.95 = 95% opaco
```

### 🎭 **Desabilitar Animações:**
```python
# Remova ou comente estas linhas:
animation: pulse 3s ease-in-out infinite;  # Emblema PRF
transition: all 0.3s ease !important;     # Efeitos hover
```

### 📏 **Ajustar Tamanhos:**
```python
# Bordas mais/menos arredondadas:
border-radius: 25px;  # Mude o valor

# Sombras mais/menos intensas:
box-shadow: 0 15px 45px rgba(0, 51, 102, 0.2);  # Mude 0.2
```

---

## 🎯 **ELEMENTOS PRINCIPAIS POR SEÇÃO**

| **Seção** | **Elemento** | **Linha Aprox.** | **Função** |
|-----------|--------------|-------------------|------------|
| **Variáveis** | `:root { ... }` | 70 | 🎨 Define paleta de cores |
| **Fundo** | `.main .block-container` | 85 | 📦 Área principal dos dados |
| **Rodovia** | `.stApp::before` | 110 | 🛣️ Efeitos de estrada |
| **Emblema** | `.stApp::after` | 140 | 🚔 Badge PRF flutuante |
| **Sidebar** | `.css-1d391kg` | 170 | 📋 Menu lateral azul |
| **Métricas** | `.metric-container` | 220 | 📊 Cartões de KPIs |
| **Cores KPI** | `[data-testid="metric-container"]` | 580 | 🌈 Cores específicas |
| **Botões** | `.stButton > button` | 650 | 🔘 Botões interativos |
| **Mobile** | `@media (max-width: 768px)` | 675 | 📱 Adaptação responsiva |

---

## 💡 **DICAS DE PERSONALIZAÇÃO**

### 🚀 **Mudanças Rápidas:**
1. **Cores:** Mude as variáveis no `:root`
2. **Transparência:** Ajuste `rgba()` values
3. **Bordas:** Modifique `border-radius`
4. **Sombras:** Altere `box-shadow`

### 🎨 **Temas Alternativos:**
```css
/* Tema Escuro */
--bg-overlay: rgba(30, 30, 30, 0.95);
--text-color: #ffffff;

/* Tema Claro */
--bg-overlay: rgba(255, 255, 255, 0.98);
--text-color: #333333;
```

### 🔍 **Localizar Elementos:**
- Use **F12** no navegador
- **Inspecione** o elemento desejado  
- Procure a **classe CSS** no código
- **Modifique** e teste!

---

## ⚡ **RELOAD AUTOMÁTICO**

Quando você **salvar** o arquivo `dashboard_interativo_tcc.py`, o Streamlit irá **recarregar automaticamente** e mostrar suas mudanças instantaneamente! 

🔄 **Não precisa reiniciar o servidor!**