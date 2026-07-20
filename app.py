import streamlit as st
import pandas as pd

# ======================================================================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ======================================================================================
st.set_page_config(page_title="Inclusão Compartilhada", page_icon="🧩", layout="wide")

# 🧪 MODO DE TESTE — deixe True para usar o CSV local (atividades_teste_50.csv) em vez
# da planilha do Google. Quando for usar o formulário real, mude para False.
MODO_TESTE = True
CSV_TESTE = "atividades_teste_50.csv"

# ⚠️ SUBSTITUA os valores abaixo pelos links reais do seu Google Forms e das planilhas
# publicadas em CSV (Arquivo > Compartilhar > Publicar na Web > CSV, no Google Sheets).
URL_RESPOSTAS_ATIVIDADES = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSkm00K4FLV_GAnJrli0Laqt4-hv35oFz14OgdRIvicxWEV0EOX8hHx1ijNVqk8uqklUKfjeKrSTFVi/pub?gid=1764416550&single=true&output=csv"
LINK_GOOGLE_FORMS_CADASTRO = "https://google.com"   # substitua pelo link do seu Forms de cadastro
LINK_GOOGLE_FORMS_AVALICAO = "https://google.com"   # substitua pelo link do seu Forms de avaliação
URL_RESPOSTAS_AVALIACOES = "https://docs.google.com/spreadsheets/d/e/2PACX-XXXXXXXXXXXXX/pub?gid=0&single=true&output=csv"

# Colunas esperadas na planilha de atividades. Se sua planilha usar nomes diferentes,
# ajuste aqui — é o único lugar que precisa mudar.
COL_IDADE = "Idade Recomendada"
COL_SERIE = "Série Escolar"
COL_DEF = "Tipo de Deficiência/Neurodivergência"
COL_TITULO = "Título da Atividade"
COL_DESC = "Descrição da Atividade"
COL_LINK = "Link do Vídeo/Conteúdo"

# Colunas esperadas na planilha de avaliações.
COL_NOME = "Nome"
COL_NOTA = "Nota"
COL_COMENTARIO = "Comentário"


def url_e_placeholder(url: str) -> bool:
    """Detecta se a URL ainda é um valor de exemplo/placeholder e não foi configurada."""
    if not url or not str(url).strip():
        return True
    url = url.strip()
    if url.rstrip("/") in ("https://google.com", "http://google.com"):
        return True
    marcadores = ["XXXXXXXXXXXXX", "SUA_PLANILHA", "COLE_AQUI", "URL_DA_SUA_PLANILHA"]
    return any(m in url for m in marcadores)


# ======================================================================================
# 2. FUNÇÃO PARA CARREGAR OS DADOS
# ======================================================================================
@st.cache_data(ttl=60, show_spinner=False)
def load_data(url: str) -> pd.DataFrame:
    """Carrega uma planilha publicada como CSV. Retorna DataFrame vazio em caso de erro,
    sem derrubar o app."""
    try:
        df = pd.read_csv(url)
        df.columns = df.columns.str.strip()
        return df
    except Exception:
        return pd.DataFrame()


def carregar_com_aviso(url: str, nome_amigavel: str, csv_local: str = None) -> pd.DataFrame:
    """Envolve load_data com mensagens claras para quem estiver configurando o app.
    Se MODO_TESTE estiver ativo e um csv_local for informado, carrega dali em vez da URL."""
    if MODO_TESTE and csv_local:
        try:
            df_local = pd.read_csv(csv_local)
            df_local.columns = df_local.columns.str.strip()
            st.caption(f"🧪 Modo de teste ativo — exibindo dados de `{csv_local}` (não é a planilha real).")
            return df_local
        except FileNotFoundError:
            st.error(
                f"❌ Modo de teste ativo, mas não encontrei o arquivo `{csv_local}` na pasta do projeto. "
                f"Coloque o CSV ao lado do `app.py` ou desative o MODO_TESTE."
            )
            return pd.DataFrame()

    if url_e_placeholder(url):
        st.info(
            f"ℹ️ A planilha de **{nome_amigavel}** ainda não foi configurada. "
            f"Publique sua planilha do Google (Arquivo → Compartilhar → Publicar na Web → CSV) "
            f"e cole o link no topo do `app.py`."
        )
        return pd.DataFrame()

    with st.spinner(f"Carregando {nome_amigavel.lower()}..."):
        df = load_data(url)

    if df.empty:
        st.warning(
            f"⚠️ Não consegui carregar a planilha de **{nome_amigavel}** agora. "
            f"Verifique se o link continua público e no formato CSV, e tente recarregar a página."
        )
    return df


df_atividades = carregar_com_aviso(URL_RESPOSTAS_ATIVIDADES, "Atividades", csv_local=CSV_TESTE)

# ======================================================================================
# 3. BARRA LATERAL (MENU E BOTÃO DE CADASTRO)
# ======================================================================================
st.sidebar.title("🧩 Menu Principal")

st.sidebar.link_button(
    "📤 Compartilhar Nova Atividade",
    LINK_GOOGLE_FORMS_CADASTRO,
    use_container_width=True,
)

st.sidebar.markdown("---")

aba_selecionada = st.sidebar.radio(
    "Navegue pela plataforma:",
    ["📚 Visualizar Atividades", "📊 Estatísticas do Projeto", "⭐ Avaliar Plataforma"],
)

# ======================================================================================
# ABA 1: VISUALIZAR ATIVIDADES
# ======================================================================================
if aba_selecionada == "📚 Visualizar Atividades":
    st.title("Ideias de Atividades Adaptadas")
    st.markdown("Use os filtros na barra lateral para encontrar os recursos ideais.")

    colunas_obrigatorias = [COL_IDADE, COL_SERIE, COL_DEF, COL_TITULO, COL_DESC, COL_LINK]
    colunas_faltando = [c for c in colunas_obrigatorias if c not in df_atividades.columns]

    if not df_atividades.empty and colunas_faltando:
        st.error(
            "❌ Sua planilha foi carregada, mas está faltando a(s) coluna(s): "
            + ", ".join(f"**{c}**" for c in colunas_faltando)
            + ". Confira se os títulos das colunas no Google Forms/Sheets batem exatamente "
            "com os nomes configurados no início do `app.py`."
        )

    if not df_atividades.empty and not colunas_faltando:
        st.sidebar.subheader("🔍 Filtrar Conteúdo")

        busca = st.sidebar.text_input("Buscar por palavra-chave")

        idades = ["Todos"] + sorted(df_atividades[COL_IDADE].dropna().astype(str).unique())
        idade_sel = st.sidebar.selectbox("Idade", idades)

        series = ["Todos"] + sorted(df_atividades[COL_SERIE].dropna().astype(str).unique())
        serie_sel = st.sidebar.selectbox("Série Escolar", series)

        deficiencias = ["Todos"] + sorted(df_atividades[COL_DEF].dropna().astype(str).unique())
        deficiencia_sel = st.sidebar.selectbox("Foco/Deficiência", deficiencias)

        df_filtrado = df_atividades.copy()

        if idade_sel != "Todos":
            df_filtrado = df_filtrado[df_filtrado[COL_IDADE].astype(str) == idade_sel]
        if serie_sel != "Todos":
            df_filtrado = df_filtrado[df_filtrado[COL_SERIE].astype(str) == serie_sel]
        if deficiencia_sel != "Todos":
            df_filtrado = df_filtrado[
                df_filtrado[COL_DEF].astype(str).str.contains(deficiencia_sel, case=False, na=False)
            ]
        if busca:
            mascara = (
                df_filtrado[COL_TITULO].astype(str).str.contains(busca, case=False, na=False)
                | df_filtrado[COL_DESC].astype(str).str.contains(busca, case=False, na=False)
            )
            df_filtrado = df_filtrado[mascara]

        st.subheader(f"Recursos Disponíveis ({len(df_filtrado)})")

        if df_filtrado.empty:
            st.info("Nenhuma atividade corresponde aos filtros selecionados. Tente ajustar ou limpar os filtros.")
        else:
            for _, row in df_filtrado.iterrows():
                with st.container(border=True):
                    titulo = row.get(COL_TITULO) or "Sem título"
                    desc = row.get(COL_DESC) or "Sem descrição"
                    idade_v = row.get(COL_IDADE) or "N/A"
                    serie_v = row.get(COL_SERIE) or "N/A"
                    def_v = row.get(COL_DEF) or "N/A"
                    link = row.get(COL_LINK)

                    st.markdown(f"### {titulo}")

                    c1, c2 = st.columns(2)
                    c1.caption(f"**Público:** {idade_v} | {serie_v}")
                    c2.caption(f"**Condição:** {def_v}")

                    st.write(desc)

                    if pd.notna(link) and str(link).strip():
                        link_str = str(link).strip()
                        if "youtube.com" in link_str or "youtu.be" in link_str:
                            st.video(link_str)
                        else:
                            st.markdown(f"[🔗 Acessar Conteúdo Externo]({link_str})")
    elif df_atividades.empty and not url_e_placeholder(URL_RESPOSTAS_ATIVIDADES):
        st.warning("Nenhuma atividade cadastrada ainda. Seja o primeiro a compartilhar uma!")

# ======================================================================================
# ABA 2: ESTATÍSTICAS DO PROJETO
# ======================================================================================
elif aba_selecionada == "📊 Estatísticas do Projeto":
    st.title("Indicadores da Plataforma")
    st.markdown("Dados em tempo real extraídos das colaborações da comunidade.")

    if not df_atividades.empty:
        total_atividades = len(df_atividades)
        col_a, col_b = st.columns(2)
        col_a.metric(label="Total de Atividades Cadastradas", value=total_atividades)
        if COL_DEF in df_atividades.columns:
            col_b.metric(
                label="Focos/Deficiências Cobertos",
                value=df_atividades[COL_DEF].nunique(dropna=True),
            )

        col_grafico1, col_grafico2 = st.columns(2)

        with col_grafico1:
            st.markdown("### Atividades por Tipo de Deficiência")
            if COL_DEF in df_atividades.columns and df_atividades[COL_DEF].notna().any():
                st.bar_chart(df_atividades[COL_DEF].value_counts())
            else:
                st.caption(f"Coluna '{COL_DEF}' não encontrada ou vazia.")

        with col_grafico2:
            st.markdown("### Distribuição por Idade")
            if COL_IDADE in df_atividades.columns and df_atividades[COL_IDADE].notna().any():
                st.area_chart(df_atividades[COL_IDADE].value_counts())
            else:
                st.caption(f"Coluna '{COL_IDADE}' não encontrada ou vazia.")
    else:
        st.info("Aguardando o envio de dados para gerar os gráficos.")

# ======================================================================================
# ABA 3: AVALIAÇÃO DA PLATAFORMA
# ======================================================================================
elif aba_selecionada == "⭐ Avaliar Plataforma":
    st.title("Sua opinião é fundamental")
    st.markdown("Ajude-nos a melhorar esta ferramenta acadêmica deixando o seu feedback.")

    col_esquerda, col_direita = st.columns([1, 2])

    with col_esquerda:
        st.markdown("### Deixe sua nota:")
        st.write("Criamos um formulário rápido para coletar notas de 1 a 5, sugestões e críticas de usabilidade.")
        st.link_button("📝 Abrir Formulário de Avaliação", LINK_GOOGLE_FORMS_AVALICAO, type="primary")

    with col_direita:
        st.markdown("### O que a comunidade está dizendo:")
        df_avaliacoes = carregar_com_aviso(URL_RESPOSTAS_AVALIACOES, "Avaliações")

        if not df_avaliacoes.empty:
            nome_col = COL_NOME if COL_NOME in df_avaliacoes.columns else df_avaliacoes.columns[0]
            nota_col = COL_NOTA if COL_NOTA in df_avaliacoes.columns else None
            coment_col = COL_COMENTARIO if COL_COMENTARIO in df_avaliacoes.columns else None

            for _, row in df_avaliacoes.tail(5).iloc[::-1].iterrows():
                nome = row.get(nome_col) or "Anônimo"

                nota_bruta = row.get(nota_col) if nota_col else 5
                try:
                    nota_val = int(float(nota_bruta))
                except (TypeError, ValueError):
                    nota_val = 5
                nota_val = max(1, min(5, nota_val))
                estrelas = "⭐" * nota_val

                comentario = row.get(coment_col) if coment_col else None
                comentario = comentario if pd.notna(comentario) and str(comentario).strip() else "Sem comentários adicionais."

                st.markdown(f"**{nome}** - {estrelas}")
                st.caption(f"\"{comentario}\"")
                st.markdown("---")
        elif not url_e_placeholder(URL_RESPOSTAS_AVALIACOES):
            st.info("Seja o primeiro a avaliar o nosso projeto!")

# ======================================================================================
# AVISO JURÍDICO FIXO NO FINAL DA BARRA LATERAL
# ======================================================================================
st.sidebar.markdown("---")
st.sidebar.caption("**Aviso Legal:**")
st.sidebar.caption(
    "Esta plataforma funciona como um indexador comunitário de livre acesso. "
    "O conteúdo dos links e vídeos externos é de responsabilidade exclusiva de seus "
    "respectivos autores e das plataformas de origem (YouTube, Instagram, etc.)."
)
