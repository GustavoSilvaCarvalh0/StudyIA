# app.py — Servidor Flask MVP (Ana - Backend)
# Versão: 1.2 | Sessão VCC: 2026-06-22
# Regra: Karpathy-style. Sem ORMs. Sem bibliotecas pesadas. SQLite nativo.
# Limite: 400 linhas | Tipos aceitos: PDF, DOCX, MP3, M4A
# RU02/RU03: Extração de texto (pypdf, python-docx) + motor de IA estruturado.
# v1.2: Configurações de IA (modo, api_key) lidas do payload. Qty questões dinâmica.

import os
import json
import sqlite3
from flask import Flask, request, jsonify, send_from_directory

try:
    from pypdf import PdfReader
    PYPDF_OK = True
except ImportError:
    PYPDF_OK = False

try:
    from docx import Document as DocxDocument
    DOCX_OK = True
except ImportError:
    DOCX_OK = False

# ── Configuração ──────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
DB_PATH = os.path.join(BASE_DIR, "database.db")
STATIC_DIR = os.path.join(BASE_DIR, "static")

# Fallbacks de ambiente (sobrescritos pelo payload do frontend em runtime)
MODO_IA_PADRAO    = os.environ.get("MODO_IA", "local")  # 'local' ou 'online'
ONLINE_API_KEY_ENV = os.environ.get("GEMINI_API_KEY", "")

TIPOS_PERMITIDOS = {"pdf", "docx", "mp3", "m4a"}
TAMANHO_MAXIMO_MB = 500

app = Flask(__name__, static_folder=STATIC_DIR)
app.config["MAX_CONTENT_LENGTH"] = TAMANHO_MAXIMO_MB * 1024 * 1024


# ── Banco de Dados ────────────────────────────────────────────────────────────
def get_db():
    """Conexão SQLite com row_factory para dicts."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def inicializar_banco():
    """Cria tabelas conforme SCHEMA.md. Idempotente."""
    with get_db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS materias (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_materia  TEXT    NOT NULL,
                timestamp     TEXT    NOT NULL DEFAULT (datetime('now'))
            );
            CREATE TABLE IF NOT EXISTS arquivos_indexados (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                materia_id    INTEGER NOT NULL,
                nome_arquivo  TEXT    NOT NULL,
                tipo_arquivo  TEXT    NOT NULL,
                caminho_local TEXT    NOT NULL,
                FOREIGN KEY (materia_id) REFERENCES materias(id)
            );
            CREATE TABLE IF NOT EXISTS resultados_estudo (
                id                INTEGER PRIMARY KEY AUTOINCREMENT,
                materia_id        INTEGER NOT NULL,
                resumo_conteudo   TEXT    NOT NULL,
                perguntas_json    TEXT    NOT NULL,
                FOREIGN KEY (materia_id) REFERENCES resultados_estudo(id)
            );
        """)
    print("[Ana] Banco inicializado em:", DB_PATH)


# ── Helpers ───────────────────────────────────────────────────────────────────
def extensao_valida(nome_arquivo: str) -> bool:
    """Valida extensão conforme RS01/RN02."""
    partes = nome_arquivo.rsplit(".", 1)
    return len(partes) == 2 and partes[1].lower() in TIPOS_PERMITIDOS


def arquivo_ja_existe(materia_id: int, nome_arquivo: str) -> bool:
    """Unicidade do arquivo por matéria (RN01)."""
    with get_db() as conn:
        row = conn.execute(
            "SELECT id FROM arquivos_indexados WHERE materia_id=? AND nome_arquivo=?",
            (materia_id, nome_arquivo)
        ).fetchone()
    return row is not None


# ── Extração de Texto ────────────────────────────────────────────────────────
def extrair_texto_pdf(caminho: str) -> str:
    if not PYPDF_OK:
        return "[ERRO] pip install pypdf"
    try:
        reader = PdfReader(caminho)
        return "\n".join(p.extract_text() or "" for p in reader.pages).strip()
    except Exception as e:
        return f"[ERRO PDF: {e}]"


def extrair_texto_docx(caminho: str) -> str:
    if not DOCX_OK:
        return "[ERRO] pip install python-docx"
    try:
        doc = DocxDocument(caminho)
        return "\n".join(p.text for p in doc.paragraphs if p.text.strip()).strip()
    except Exception as e:
        return f"[ERRO DOCX: {e}]"


def extrair_texto_arquivo(caminho: str, tipo: str) -> str:
    """Roteia para o extrator correto pelo tipo."""
    if tipo == "pdf":  return extrair_texto_pdf(caminho)
    if tipo == "docx": return extrair_texto_docx(caminho)
    return f"[ÁUDIO: {os.path.basename(caminho)} — transcrição pendente]"

# ── Motor de IA ───────────────────────────────────────────────────────────────
def _instrucao_resumo(nome_materia: str, tamanho_resumo: str) -> str:
    """Retorna a instrução de resumo correspondente ao nível escolhido."""
    if tamanho_resumo == "longo":
        return (
            f"Gere um resumo COMPLETO e denso sobre '{nome_materia}' com a seguinte estrutura OBRIGATÓRIA em Markdown:\n"
            "## 1. Introdução\nContextualize o tema, sua relevância e o que o aluno dominará.\n"
            "## 2. Conceitos-Chave Explicados Detalhadamente\n"
            "Para cada conceito central, escreva no mínimo 3 parágrafos explicativos, com definição, mecanismo e implicações.\n"
            "## 3. Exemplos Práticos Extraídos do Texto\n"
            "Cite e explique pelo menos 2 exemplos concretos do conteúdo fornecido.\n"
            "## 4. Glossário de Termos Técnicos\n"
            "Liste os principais termos técnicos com definições precisas e objetivas.\n"
            "PROIBIDO: listas vagas de tópicos sem explicação. Cada seção deve ser substantiva."
        )
    if tamanho_resumo == "curto":
        return (
            f"Gere um resumo CONCISO mas TECNICAMENTE RIGOROSO sobre '{nome_materia}'.\n"
            "Estrutura obrigatória:\n"
            "## Síntese\nUm parágrafo coeso explicando o núcleo do conteúdo.\n"
            "## Pontos Essenciais\nDe 3 a 5 pontos, cada um com 1-2 frases explicativas (não apenas o nome do tópico).\n"
            "PROIBIDO: bullets com uma única palavra ou frase genérica sem contexto."
        )
    # topicos (padrão)
    return (
        f"Gere um mapa de tópicos ESTRUTURADO e TECNICAMENTE PRECISO sobre '{nome_materia}'.\n"
        "Cada tópico deve conter: nome em negrito + frase de explicação objetiva (mínimo 15 palavras).\n"
        "PROIBIDO: listar nomes de tópicos sem nenhuma explicação associada."
    )


def _construir_prompt_sistema(nome_materia: str, tamanho_resumo: str, tipo_perguntas: str, quantidade_questoes: int) -> str:
    """Prompt completo para APIs online (Gemini/OpenAI) — inclui formato de perguntas."""
    instrucao_resumo = _instrucao_resumo(nome_materia, tamanho_resumo)

    formato_perguntas = (
        '{"id": N, "enunciado": "...", "opcoes": ["A) ...", "B) ...", "C) ...", "D) ..."], "resposta_correta": "A) ..."}'
        if tipo_perguntas in ("multipla_escolha", "misto")
        else '{"id": N, "enunciado": "...", "opcoes": [], "resposta_correta": "Resposta dissertativa completa aqui."}'
    )

    return f"""Você é um professor universitário especialista em produção de material didático técnico de alta qualidade.

REGRAS INEGOCIÁVEIS:
1. Baseie-se EXCLUSIVAMENTE no contexto fornecido pelo usuário. Não invente informações.
2. {instrucao_resumo}
3. Gere EXATAMENTE {quantidade_questoes} perguntas no estilo '{tipo_perguntas}'.
4. O retorno DEVE ser um objeto JSON VÁLIDO. Sem crases, sem markdown ao redor do JSON.

FORMATO EXATO OBRIGATÓRIO:
{{
  "resumo": "Texto do resumo em Markdown aqui...",
  "perguntas": [
    {formato_perguntas}
  ]
}}
"""

def _sanitizar_json(texto: str) -> str:
    """
    Remove artefatos que o Llama3 insere mesmo com format='json':
    blocos ```json ... ```, texto antes/depois do objeto e espaços extras.
    Garante que json.loads receba uma string limpa.
    """
    import re
    # Remove blocos de código markdown com ou sem linguagem
    texto = re.sub(r'```(?:json)?\s*', '', texto)
    texto = re.sub(r'```', '', texto)
    # Extrai apenas o primeiro objeto JSON encontrado (entre { e })
    match = re.search(r'\{.*\}', texto, re.DOTALL)
    return match.group(0).strip() if match else texto.strip()


def chamar_ia(
    nome_materia: str,
    contexto: str,
    tamanho_resumo: str,
    tipo_perguntas: str,
    quantidade_questoes: int = 5,
    modo_ia: str = None,
    api_key: str = None,
    provider: str = "gemini"
) -> dict:
    """Motor de IA: resumo + perguntas. Payload tem prioridade sobre env."""
    modo_efetivo = modo_ia or MODO_IA_PADRAO
    chave_efetiva = api_key or ONLINE_API_KEY_ENV

    prompt_sistema = _construir_prompt_sistema(nome_materia, tamanho_resumo, tipo_perguntas, quantidade_questoes)
    prompt_usuario = f"Contexto extraído do material de estudo:\n\n{contexto}"

    try:
        if modo_efetivo == "local":
            import ollama
            print(f"[Ana] Chamando IA local (ollama/llama3:8b) — {quantidade_questoes} questões...")

            # Prompt local dedicado: esquema JSON explícito com chaves literais
            # O Llama3 precisa ver as chaves exatas para o JSON mode ancorar corretamente.
            prompt_local = (
                f"Você é um assistente de estudos. Analise o contexto e responda "
                f"EXCLUSIVAMENTE com um objeto JSON válido no seguinte esquema:\n"
                f'{{\n'
                f'  "resumo": "Texto denso e detalhado do resumo em Markdown aqui...",\n'
                f'  "perguntas": [\n'
                f'    {{"id": 1, "enunciado": "Pergunta aqui", '
                f'"opcoes": ["A) ...", "B) ...", "C) ...", "D) ..."], '
                f'"resposta_correta": "A) ..."}}\n'
                f'  ]\n'
                f'}}\n\n'
                f"REGRAS:\n"
                f"1. Baseie-se APENAS no contexto fornecido. Não invente fatos.\n"
                f"2. {_instrucao_resumo(nome_materia, tamanho_resumo)}\n"
                f"3. Gere EXATAMENTE {quantidade_questoes} pergunta(s) no estilo '{tipo_perguntas}'.\n"
                f"4. Não adicione saudações, explicações, blocos ```json nem nenhum texto fora do JSON.\n"
                f"5. A matéria é: '{nome_materia}'."
            )

            resposta = ollama.chat(
                model='llama3:8b',
                messages=[
                    {'role': 'system', 'content': prompt_local},
                    {'role': 'user',   'content': prompt_usuario}
                ],
                format='json'
            )
            conteudo = resposta['message']['content']

        elif provider == "openai":
            from openai import OpenAI
            print(f"[Ana] Chamando IA online (OpenAI) — {quantidade_questoes} questões...")
            if not chave_efetiva:
                raise ValueError("Chave de API OpenAI não fornecida. Cole sua chave no painel de IA.")
            client = OpenAI(api_key=chave_efetiva)
            resposta = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": prompt_sistema},
                    {"role": "user",   "content": prompt_usuario}
                ],
                response_format={"type": "json_object"}
            )
            conteudo = resposta.choices[0].message.content

        else:  # gemini (padrão online)
            import google.generativeai as genai
            print(f"[Ana] Chamando IA online (Gemini) — {quantidade_questoes} questões...")
            if not chave_efetiva:
                raise ValueError("Chave de API Gemini não fornecida. Cole sua chave no painel de IA.")
            genai.configure(api_key=chave_efetiva)
            modelo = genai.GenerativeModel('gemini-2.0-flash', system_instruction=prompt_sistema)
            resposta = modelo.generate_content(
                prompt_usuario,
                generation_config={"response_mime_type": "application/json"}
            )
            conteudo = resposta.text

        # ── Parse do JSON com sanitição e tratamento isolado ──
        try:
            conteudo_limpo = _sanitizar_json(conteudo)
            dados = json.loads(conteudo_limpo)

            # Valida chaves obrigatórias antes de retornar
            if "resumo" not in dados or "perguntas" not in dados:
                chaves = list(dados.keys())
                print(f"[ERRO] JSON válido mas sem as chaves esperadas. Chaves recebidas: {chaves}")
                return {
                    "resumo": (
                        f"⚠️ A IA retornou JSON sem as chaves esperadas.\n"
                        f"Chaves recebidas: {chaves}\n"
                        f"Tente reduzir o número de arquivos ou usar o modo Online."
                    ),
                    "perguntas": []
                }
        except (json.JSONDecodeError, TypeError) as json_err:
            print(f"[ERRO] Resposta da IA não é JSON válido. Conteúdo recebido: {conteudo[:300]!r}")
            return {
                "resumo": (
                    "⚠️ A IA retornou uma resposta em formato inesperado (não-JSON).\n"
                    "Isso normalmente acontece quando o contexto é muito longo ou o modelo não seguiu as instruções.\n"
                    f"Detalhe técnico: {json_err}"
                ),
                "perguntas": []
            }

        return {
            "resumo": dados.get("resumo", "[Erro: IA não retornou o campo 'resumo']"),
            "perguntas": dados.get("perguntas", [])
        }

    except Exception as e:
        print(f"[ERRO] Falha no motor de IA ({modo_efetivo}/{provider}): {e}")
        return {
            "resumo": (
                f"❌ Falha ao se comunicar com o motor de IA (modo: {modo_efetivo}).\n"
                f"Verifique se o Ollama está rodando (modo local) ou se a chave de API é válida (modo online).\n"
                f"Detalhe técnico: {e}"
            ),
            "perguntas": []
        }

# ── Rotas ────────────────────────────────────────────────────────────────────
@app.route("/")
def index():
    """Serve o index.html da pasta static/."""
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/<path:filename>")
def static_files(filename):
    return send_from_directory(STATIC_DIR, filename)


@app.route("/api/registrar", methods=["POST"])
def registrar_materia():
    """POST /api/registrar — registra matéria e retorna materia_id."""
    dados = request.get_json(silent=True)
    if not dados or "nome_materia" not in dados:
        return jsonify({"erro": "Campo 'nome_materia' é obrigatório."}), 400

    nome = dados["nome_materia"].strip()
    if not nome:
        return jsonify({"erro": "Nome da matéria não pode ser vazio."}), 400

    with get_db() as conn:
        cursor = conn.execute(
            "INSERT INTO materias (nome_materia) VALUES (?)", (nome,)
        )
        materia_id = cursor.lastrowid

    return jsonify({"materia_id": materia_id, "mensagem": f"Matéria '{nome}' registrada."}), 201


@app.route("/api/processar", methods=["POST"])
def processar_arquivos():
    """POST /api/processar — extrai texto, chama IA, persiste e retorna resultado."""
    # ── Validação de entradas ──
    materia_id_str = request.form.get("materia_id", "").strip()
    if not materia_id_str or not materia_id_str.isdigit():
        return jsonify({"erro": "materia_id inválido ou ausente."}), 400

    materia_id = int(materia_id_str)

    # Verifica se a matéria existe
    with get_db() as conn:
        materia = conn.execute(
            "SELECT id, nome_materia FROM materias WHERE id=?", (materia_id,)
        ).fetchone()

    if not materia:
        return jsonify({"erro": f"Matéria id={materia_id} não encontrada."}), 404

    arquivos = request.files.getlist("arquivos[]")
    if not arquivos or all(a.filename == "" for a in arquivos):
        return jsonify({"erro": "Nenhum arquivo enviado (RN02)."}), 400

    # ── Processa cada arquivo ──
    salvos = []
    ignorados = []
    blocos_texto = []   # contexto consolidado para a IA

    for arquivo in arquivos:
        nome = arquivo.filename
        if not extensao_valida(nome):
            ignorados.append({"arquivo": nome, "motivo": "Tipo não suportado (PDF, DOCX, MP3, M4A)."})
            continue

        if arquivo_ja_existe(materia_id, nome):
            ignorados.append({"arquivo": nome, "motivo": "Arquivo já indexado (RN01)."})
            continue

        # Salva fisicamente
        destino_dir = os.path.join(UPLOAD_DIR, str(materia_id))
        os.makedirs(destino_dir, exist_ok=True)
        caminho = os.path.join(destino_dir, nome)
        arquivo.save(caminho)

        extensao = nome.rsplit(".", 1)[1].lower()

        with get_db() as conn:
            conn.execute(
                """INSERT INTO arquivos_indexados
                   (materia_id, nome_arquivo, tipo_arquivo, caminho_local)
                   VALUES (?, ?, ?, ?)""",
                (materia_id, nome, extensao, caminho)
            )

        # Extrai texto do arquivo salvo
        texto = extrair_texto_arquivo(caminho, extensao)
        if texto:
            blocos_texto.append(f"=== {nome} ===\n{texto}")

        salvos.append(nome)
        print(f"[Ana] Arquivo salvo e indexado: {nome} ({extensao}, {len(texto)} chars)")

    if not salvos:
        return jsonify({"erro": "Nenhum arquivo válido processado.", "ignorados": ignorados}), 422

    # ── Consolida contexto e aplica trava de janela de contexto ──
    tamanho_resumo    = request.form.get("tamanho_resumo", "curto")
    tipo_perguntas    = request.form.get("tipo_perguntas", "multipla_escolha")
    modo_ia           = request.form.get("modo_ia", MODO_IA_PADRAO)
    api_key           = request.form.get("api_key", "").strip()
    nome_materia      = dict(materia)["nome_materia"]
    contexto_bruto    = "\n\n".join(blocos_texto)

    # Correção 1: curto-circuito explícito — modo local ignora provider online
    if modo_ia == "local":
        provider = "local"
    else:
        provider = request.form.get("provider", "gemini")  # 'gemini' | 'openai'

    # Correção 2: trava de janela de contexto (Karpathy-style)
    # Ollama local: ~8k tokens ≈ 40.000 chars | APIs online: ~60k tokens ≈ 240.000 chars
    LIMITE_LOCAL  = 40_000
    LIMITE_ONLINE = 240_000
    limite = LIMITE_LOCAL if modo_ia == "local" else LIMITE_ONLINE

    if len(contexto_bruto) > limite:
        contexto = contexto_bruto[:limite]
        print(f"[Ana] ⚠️  Contexto cortado: {len(contexto_bruto):,} → {limite:,} chars (trava de janela de contexto)")
    else:
        contexto = contexto_bruto

    # Valida e limita quantidade de questões (RS: min 1, max 20)
    try:
        quantidade_questoes = int(request.form.get("quantidade_questoes", 5))
        quantidade_questoes = max(1, min(20, quantidade_questoes))
    except (ValueError, TypeError):
        quantidade_questoes = 5

    print(f"[Ana] Contexto: {len(contexto):,} chars | modo: {modo_ia} | provider: {provider} | questões: {quantidade_questoes}")
    resultado = chamar_ia(
        nome_materia, contexto, tamanho_resumo, tipo_perguntas,
        quantidade_questoes=quantidade_questoes,
        modo_ia=modo_ia,
        api_key=api_key if api_key else None,
        provider=provider
    )

    # Persiste resultado
    with get_db() as conn:
        conn.execute(
            """INSERT INTO resultados_estudo (materia_id, resumo_conteudo, perguntas_json)
               VALUES (?, ?, ?)""",
            (materia_id, resultado["resumo"], json.dumps(resultado["perguntas"], ensure_ascii=False))
        )

    return jsonify({
        "id": materia_id,
        "nome_materia": nome_materia,
        "resumo": resultado["resumo"],
        "perguntas": resultado["perguntas"],
        "arquivos_salvos": salvos,
        "ignorados": ignorados
    }), 200


@app.route("/api/historico", methods=["GET"])
def listar_historico():
    """GET /api/historico — matérias com resultados mais recentes."""
    with get_db() as conn:
        rows = conn.execute("""
            SELECT m.id, m.nome_materia, m.timestamp,
                   r.resumo_conteudo, r.perguntas_json
            FROM materias m
            LEFT JOIN resultados_estudo r ON r.materia_id = m.id
            ORDER BY m.timestamp DESC
        """).fetchall()

    historico = []
    for row in rows:
        item = dict(row)
        if item["perguntas_json"]:
            item["perguntas"] = json.loads(item["perguntas_json"])
        del item["perguntas_json"]
        historico.append(item)

    return jsonify(historico), 200


# ── Inicialização ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    inicializar_banco()
    print("[Ana] Servidor iniciando em http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)
