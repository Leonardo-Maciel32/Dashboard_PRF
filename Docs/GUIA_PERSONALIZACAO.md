# 🎨 GUIA DE PERSONALIZAÇÃO - Dashboard PRF HTML/CSS

## ✅ **Arquivos Criados**

Você agora tem uma versão HTML completa do dashboard PRF:

- **`dashboard.html`** - Estrutura principal
- **`style.css`** - Todos os estilos e design 
- **`script.js`** - Interatividade e funcionalidades
- **`GUIA_PERSONALIZACAO.md`** - Este guia

## 🎯 **Como Personalizar**

### 🖼️ **1. Mudar Imagem de Fundo**

**Arquivo:** `style.css` (linha ~15)
```css
.background-overlay {
    background: 
        linear-gradient(rgba(255, 255, 255, 0.15), rgba(255, 255, 255, 0.25)),
        url('assets/background.jpg'); /* ← EDITE AQUI */
}
```

**Opções:**
- `url('assets/minha-imagem.jpg')` - Imagem local
- `url('https://exemplo.com/imagem.jpg')` - Imagem online
- Altere a opacidade: `rgba(255, 255, 255, 0.3)` = mais transparente

### 🎨 **2. Cores do Tema**

**Arquivo:** `style.css` (adicione no final)
```css
:root {
    --primary-color: #003366;    /* Azul principal */
    --secondary-color: #0066cc;  /* Azul secundário */
    --accent-color: #FFD700;     /* Dourado PRF */
    --danger-color: #cc0000;     /* Vermelho mortes */
    --success-color: #009900;    /* Verde ilesos */
}
```

### 📊 **3. Personalizar Métricas (KPIs)**

**Arquivo:** `style.css` (procure por `.metric-card`)
```css
/* Mudar cores individuais */
.metric-card.accidents { 
    background: linear-gradient(135deg, #e3f2fd 0%, #1976d2 100%);
    color: white;
}

.metric-card.deaths {
    background: linear-gradient(135deg, #ffebee 0%, #d32f2f 100%);
    color: white;
}
```

### 🎛️ **4. Layout da Sidebar**

**Arquivo:** `style.css` (procure por `.sidebar`)
```css
.sidebar {
    width: 400px;           /* Largura */
    background: linear-gradient(180deg, 
        #1a237e 0%,        /* Cor superior */
        #3f51b5 100%       /* Cor inferior */
    );
}
```

### 📈 **5. Área dos Gráficos**

**Arquivo:** `style.css` (procure por `.chart-container`)
```css
.chart-container {
    background: rgba(248, 249, 250, 0.98);  /* Fundo dos gráficos */
    border: 2px solid #007bff;              /* Borda azul */
    box-shadow: 0 8px 25px rgba(0,123,255,0.15); /* Sombra */
}
```

## 🔧 **Modificações Avançadas**

### 🏗️ **1. Adicionar Nova Seção**

**Arquivo:** `dashboard.html` (adicione antes do footer)
```html
<section class="nova-secao">
    <h3>📋 Minha Nova Seção</h3>
    <div class="conteudo-personalizado">
        <!-- Seu conteúdo aqui -->
    </div>
</section>
```

**Arquivo:** `style.css` (adicione o estilo)
```css
.nova-secao {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 15px;
    padding: 2rem;
    margin: 2rem 0;
}
```

### 🎮 **2. Adicionar Interatividade**

**Arquivo:** `script.js` (adicione nova função)
```javascript
function minhaFuncao() {
    console.log('Minha função personalizada!');
    showNotification('Ação executada!', 'success');
}

// Adicionar event listener
document.addEventListener('DOMContentLoaded', function() {
    const meuBotao = document.getElementById('meu-botao');
    if (meuBotao) {
        meuBotao.addEventListener('click', minhaFuncao);
    }
});
```

### 📱 **3. Responsividade Personalizada**

**Arquivo:** `style.css` (adicione no final)
```css
/* Para tablets */
@media (max-width: 1024px) {
    .kpis {
        grid-template-columns: repeat(2, 1fr);
    }
}

/* Para celulares */
@media (max-width: 480px) {
    .main-header h1 {
        font-size: 1.8rem;
    }
    
    .metric-card {
        padding: 1rem;
    }
}
```

## 🎨 **Temas Pré-definidos**

### 🌙 **Tema Escuro**
```css
body.dark-theme {
    background-color: #1a1a1a;
    color: #ffffff;
}

body.dark-theme .main-content {
    background: rgba(30, 30, 30, 0.95);
}

body.dark-theme .metric-card {
    background: rgba(45, 45, 45, 0.9);
    color: white;
}
```

### 🎖️ **Tema Oficial PRF**
```css
body.prf-official {
    --primary-color: #003366;
    --secondary-color: #FFD700;
}

body.prf-official .main-header {
    background: linear-gradient(135deg, #003366 0%, #FFD700 100%);
}
```

## 🔗 **Integração com Bibliotecas**

### 📊 **Chart.js (Gráficos)**
```html
<!-- Adicione no <head> do dashboard.html -->
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
```

### 🎨 **Bootstrap (UI)**
```html
<!-- Adicione no <head> do dashboard.html -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
```

### 🔧 **jQuery (Interatividade)**
```html
<!-- Adicione antes do </body> -->
<script src="https://code.jquery.com/jquery-3.6.0.min.js"></script>
```

## 📁 **Estrutura de Arquivos Recomendada**

```
Dash_PRF/
├── dashboard.html          ← Arquivo principal
├── style.css              ← Estilos principais
├── script.js              ← Funcionalidades
├── GUIA_PERSONALIZACAO.md  ← Este guia
├── assets/
│   ├── background.jpg      ← Sua imagem de fundo
│   ├── logo-prf.png       ← Logo (opcional)
│   └── icons/             ← Ícones personalizados
├── css/
│   ├── themes.css         ← Temas alternativos
│   └── components.css     ← Componentes extras
└── js/
    ├── charts.js          ← Configuração de gráficos
    └── utils.js           ← Funções utilitárias
```

## 🚀 **Como Visualizar**

### 💻 **Método 1: Abrir Diretamente**
1. Navegue até a pasta do projeto
2. Clique duas vezes em `dashboard.html`
3. Abrirá no seu navegador padrão

### 🌐 **Método 2: Servidor Local**
```bash
# No terminal, na pasta do projeto:
python -m http.server 8000
# Abra: http://localhost:8000/dashboard.html
```

### 🔄 **Método 3: VS Code Live Server**
1. Instale a extensão "Live Server"
2. Clique direito em `dashboard.html`
3. Selecione "Open with Live Server"

## 💡 **Dicas de Personalização**

### 🎯 **1. Cores Intuitivas**
- ❌ Vermelho: Mortes, erros
- 🟡 Amarelo: Alertas, feridos
- ✅ Verde: Sucesso, ilesos
- 🔵 Azul: Informação, totais

### 📐 **2. Espaçamento Consistente**
- Use múltiplos de 0.5rem (8px, 16px, 24px, 32px)
- Mantenha margens uniformes entre seções

### 🎨 **3. Tipografia**
```css
/* Hierarquia de textos */
h1 { font-size: 2.5rem; font-weight: bold; }
h2 { font-size: 2rem; font-weight: 600; }
h3 { font-size: 1.5rem; font-weight: 500; }
p  { font-size: 1rem; line-height: 1.6; }
```

### 🌈 **4. Paleta de Cores PRF**
```css
/* Cores oficiais e variações */
#003366  /* Azul escuro principal */
#0066cc  /* Azul médio */
#3399ff  /* Azul claro */
#FFD700  /* Dourado oficial */
#FFA500  /* Laranja segurança */
#cc0000  /* Vermelho alerta */
#009900  /* Verde sucesso */
```

## 🔧 **Solução de Problemas**

### ❌ **Imagem não aparece:**
- Verifique o caminho em `style.css`
- Certifique-se que a imagem está na pasta `assets/`

### 🎨 **Estilos não aplicam:**
- Limpe o cache do navegador (Ctrl+F5)
- Verifique se não há erros no console (F12)

### 📱 **Não funciona no mobile:**
- Adicione viewport meta tag no HTML
- Teste as media queries no CSS

---

## 🎉 **Pronto para Personalizar!**

Agora você tem controle total sobre o design do dashboard PRF. Edite os arquivos conforme suas necessidades e crie a interface perfeita para seu projeto!

**Comandos úteis:**
- `Ctrl+S` - Salvar alterações
- `F5` - Recarregar página
- `F12` - Abrir ferramentas de desenvolvedor
- `Ctrl+Shift+I` - Inspecionar elemento