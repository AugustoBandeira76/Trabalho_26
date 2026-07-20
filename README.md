# 🧩 Inclusão Compartilhada

A Streamlit web application for sharing and discovering adaptive activities for inclusive education.

## 📋 Features

- **📚 Activity Browser**: View and filter adaptive activities by:
  - Recommended age
  - School grade level
  - Type of disability/neurodivergence
  - Keywords search
  
- **📊 Project Statistics**: Real-time dashboard showing:
  - Total activities registered
  - Distribution by disability type
  - Age group distribution
  
- **⭐ Platform Evaluation**: Community feedback collection with:
  - 1-5 star ratings
  - User comments
  - Latest reviews display

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## ⚙️ Configuration

### Test Mode
The app includes a test mode for development. In `app.py`, set:
```python
MODO_TESTE = True
CSV_TESTE = "atividades_teste_50.csv"
```

This loads test data from the CSV instead of Google Sheets.

### Google Forms Integration

To connect with real data:

1. **Activities Sheet** - Publish a Google Sheet as CSV:
   - File → Share → Publish to Web → CSV
   - Update `URL_RESPOSTAS_ATIVIDADES` in `app.py`

2. **Registration Form** - Replace `LINK_GOOGLE_FORMS_CADASTRO` with your Google Form link

3. **Evaluation Form** - Replace `LINK_GOOGLE_FORMS_AVALICAO` with your Google Form link

### Column Names

Ensure your Google Sheets use these column names (or update them in `app.py`):

**Activities Sheet:**
- `Idade Recomendada` - Recommended age range
- `Série Escolar` - School grade level
- `Tipo de Deficiência/Neurodivergência` - Disability/neurodivergence type
- `Título da Atividade` - Activity title
- `Descrição da Atividade` - Activity description
- `Link do Vídeo/Conteúdo` - External link or YouTube link

**Evaluations Sheet:**
- `Nome` - User name
- `Nota` - Rating (1-5)
- `Comentário` - Comment

## 📁 File Structure

```
.
├── app.py                        # Main application
├── requirements.txt              # Python dependencies
├── atividades_teste_50.csv       # Sample test data
├── .streamlit/
│   └── config.toml              # Streamlit theme configuration
├── Introdução_1.01.pdf          # Documentation (Portuguese)
└── README.md                     # This file
```

## 🎨 Customization

### Theme
The app uses a custom theme configured in `.streamlit/config.toml`:
- Primary Color: `#4A90E2` (Blue)
- Background: `#F4F6F9` (Light Gray)
- Text: `#2C3E50` (Dark Gray)

## 📝 Data Format

### CSV Test Data Example
```
Idade Recomendada,Série Escolar,Tipo de Deficiência/Neurodivergência,Título da Atividade,Descrição da Atividade,Link do Vídeo/Conteúdo
4-6,Pré-escolar,Autismo,Atividade de Cores,Reconhecimento de cores,...,https://youtube.com/watch?v=...
```

## 🔗 External Content

This platform indexes community-contributed content. External links and videos are the responsibility of their original authors and hosting platforms (YouTube, Instagram, etc.).

## 📄 License

See project documentation for license information.

## 🤝 Contributing

Activities can be submitted through the "Compartilhar Nova Atividade" (Share New Activity) button in the app sidebar.

## ⚠️ Disclaimer

This is a community-driven platform for sharing adaptive activities. The content of external links and videos is the exclusive responsibility of their respective authors and source platforms.

---

**Made with ❤️ for inclusive education**
