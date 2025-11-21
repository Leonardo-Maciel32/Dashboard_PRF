# GUIA COMPLETO: Como Adicionar Imagem JPG como Fundo do Dashboard PRF

## ✅ RESUMO DA IMPLEMENTAÇÃO

Seu dashboard já foi modificado para suportar imagem de fundo! As alterações foram feitas no arquivo `dashboard_interativo_tcc.py`.

## 🎯 COMO USAR

### 1. PREPARAR A IMAGEM
- **Formato:** JPG, JPEG ou PNG
- **Tamanho:** Máximo 2MB (recomendado para performance)
- **Resolução:** 1920x1080 ou similar
- **Nome:** `background.jpg` (pode ser outro, mas ajuste o código)

### 2. ONDE COLOCAR A IMAGEM
```
Dash_PRF/
├── assets/
│   ├── background.jpg  ← COLOQUE SUA IMAGEM AQUI
│   └── prf_background.txt
├── dashboard_interativo_tcc.py
└── ...
```

### 3. O QUE JÁ FOI IMPLEMENTADO

#### ✅ Função para carregar imagem:
```python
def get_base64_image(image_path):
    """Converte imagem para base64"""
    import base64
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception:
        return None
```

#### ✅ CSS dinâmico no dashboard:
- Se a imagem existir → usa como fundo
- Se não existir → usa os gradientes originais
- Caminho configurado: `"assets/background.jpg"`

### 4. PERSONALIZAR OPACIDADE

No código atual, a opacidade está em:
```css
linear-gradient(rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.2))
```

**Para ajustar:**
- `0.0` = Imagem muito visível (transparente)
- `0.2` = Imagem bem visível 
- `0.5` = Imagem equilibrada
- `0.8` = Imagem mais sutil (mais opaca)

### 5. USAR IMAGEM DIFERENTE

Para usar outra imagem ou caminho, altere esta linha no `dashboard_interativo_tcc.py`:
```python
background_image_path = "assets/background.jpg"  # ← ALTERE AQUI
```

Exemplos:
```python
background_image_path = "assets/prf_rodovia.jpg"
background_image_path = "images/fundo_prf.png" 
background_image_path = "C:/Users/usuario/minha_imagem.jpg"
```

## 🧪 TESTAR A FUNCIONALIDADE

1. **Arquivo de teste criado:** `test_background.py`
   ```bash
   cd "C:\Users\leona\OneDrive\Área de Trabalho\Dash_PRF"
   streamlit run test_background.py
   ```

2. **Ou direto no dashboard principal:**
   ```bash
   streamlit run dashboard_interativo_tcc.py
   ```

## 🎨 OPÇÕES AVANÇADAS

### Imagem no Sidebar:
```css
.css-1d391kg {
    background: 
        linear-gradient(rgba(0, 17, 34, 0.9), rgba(0, 51, 102, 0.8)),
        url("data:image/jpeg;base64,SUA_IMAGEM_BASE64");
    background-size: cover;
    background-position: center;
}
```

### Múltiplas imagens por seção:
```css
/* Header */
.main-header {
    background: url("data:image/jpeg;base64,IMAGEM1");
}

/* Conteúdo principal */
.main .block-container {
    background: url("data:image/jpeg;base64,IMAGEM2");
}
```

## ⚠️ IMPORTANTE

1. **Performance:** Imagens grandes (>5MB) podem deixar o dashboard lento
2. **Legibilidade:** Use opacidade adequada para manter textos legíveis
3. **Fallback:** O código já tem fallback para gradientes se imagem falhar
4. **Formato:** JPG é mais leve que PNG para fotos

## 🔧 PROBLEMAS COMUNS

**❌ Imagem não aparece:**
- Verifique se o arquivo existe no caminho correto
- Confirme se o nome está correto (case-sensitive no Linux)
- Teste com imagem menor primeiro

**❌ Dashboard lento:**
- Comprima a imagem (use ferramentas online)
- Reduza resolução se necessário
- Converta PNG para JPG se for foto

**❌ Texto ilegível:**
- Aumente opacidade do overlay
- Use cores mais contrastantes nos textos
- Adicione sombras nos textos (text-shadow)

## 💡 DICAS EXTRAS

- **Imagens da PRF:** Procure fotos de viaturas, rodovias, uniformes
- **Blur:** Adicione `backdrop-filter: blur(5px)` para efeito desfocado
- **Animação:** Use CSS animations para efeitos sutis
- **Responsivo:** Teste em diferentes tamanhos de tela

## 📝 EXEMPLO DE CSS PERSONALIZADO

Para mais controle, adicione este CSS customizado:

```css
.stApp {
    background: 
        /* Overlay com opacidade */
        linear-gradient(
            rgba(0, 51, 102, 0.3), 
            rgba(255, 255, 255, 0.2)
        ),
        /* Sua imagem */
        url("data:image/jpeg;base64,SUA_IMAGEM_BASE64");
    background-size: cover;
    background-position: center top;
    background-attachment: fixed;
    background-blend-mode: overlay; /* Efeito de mistura */
}
```