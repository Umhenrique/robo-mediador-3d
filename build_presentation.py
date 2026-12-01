"""
Gerador da Apresentacao de Slides (PowerPoint .pptx) do Projeto Bento 3D
Identidade visual: Conceito 2 (Minimalismo Clinico-Afetivo - Alabastro, Carvao, Ambar e Verde Floresta)
Sem emojis, com blocos de codigo reais do projeto e renders 3D das malhas STL.
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.dirname(__file__)
HW_DIR = os.path.join(BASE_DIR, "hardware_3d")
OUT_PPTX = os.path.join(BASE_DIR, "Apresentacao_Bento_3D_IC.pptx")

# Paleta do Conceito 2 (Minimalismo Clinico-Afetivo)
C_BG = RGBColor(0xF5, 0xF5, 0xF7)       # Fundo alabastro
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)    # Cartoes brancos
C_TEXT = RGBColor(0x14, 0x14, 0x13)     # Carvao escuro
C_MUTED = RGBColor(0x57, 0x56, 0x53)    # Cinza editorial
C_BORDER = RGBColor(0xDF, 0xDE, 0xDA)   # Borda sutil
C_AMBER = RGBColor(0xD4, 0x94, 0x2A)    # Ambar quente (destaque voz)
C_FOREST = RGBColor(0x2D, 0x5A, 0x3C)   # Verde floresta (destaque cientifico/acao)
C_CODE_BG = RGBColor(0x18, 0x1B, 0x22)  # Fundo escuro para trechos de codigo
C_CODE_FG = RGBColor(0xE6, 0xED, 0xF3)  # Texto claro de codigo
C_CODE_ACC = RGBColor(0xF0, 0xC6, 0x74) # Destaque no cabecalho do codigo

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK_LAYOUT = prs.slide_layouts[6]


def new_slide(title_text=None, subtitle_text=None, slide_num=None):
    slide = prs.slides.add_slide(BLANK_LAYOUT)
    # Fundo alabastro
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = C_BG

    if title_text:
        # Barra fina superior verde floresta
        bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.08))
        bar.fill.solid()
        bar.fill.fore_color.rgb = C_FOREST
        bar.line.fill.background()

        # Titulo
        tb = slide.shapes.add_textbox(Inches(0.65), Inches(0.32), Inches(11.5), Inches(0.6))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = "Calibri"
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = C_TEXT

        if subtitle_text:
            sb = slide.shapes.add_textbox(Inches(0.65), Inches(0.88), Inches(11.8), Inches(0.4))
            stf = sb.text_frame
            stf.word_wrap = True
            sp = stf.paragraphs[0]
            sp.text = subtitle_text
            sp.font.name = "Calibri"
            sp.font.size = Pt(14)
            sp.font.color.rgb = C_MUTED

    if slide_num is not None:
        ft = slide.shapes.add_textbox(Inches(0.65), Inches(7.05), Inches(12.0), Inches(0.3))
        ftf = ft.text_frame
        fp = ftf.paragraphs[0]
        fp.text = f"Bento 3D — Robô Mediador Social com LLM Local  |  Inteligência Computacional"
        fp.font.name = "Calibri"
        fp.font.size = Pt(10)
        fp.font.color.rgb = C_MUTED

        nb = slide.shapes.add_textbox(Inches(12.0), Inches(7.05), Inches(0.7), Inches(0.3))
        ntf = nb.text_frame
        np_ = ntf.paragraphs[0]
        np_.text = f"{slide_num:02d}"
        np_.alignment = PP_ALIGN.RIGHT
        np_.font.name = "Calibri"
        np_.font.size = Pt(11)
        np_.font.bold = True
        np_.font.color.rgb = C_FOREST

    return slide


def add_card(slide, left, top, width, height, fill_color=C_WHITE, border_color=C_BORDER):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.0)
    return shape


def add_bullets(slide, left, top, width, height, items, font_size=14, space_after=8):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, (bold_prefix, body) in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if bold_prefix:
            r1 = p.add_run()
            r1.text = bold_prefix + " "
            r1.font.name = "Calibri"
            r1.font.size = Pt(font_size)
            r1.font.bold = True
            r1.font.color.rgb = C_TEXT
        r2 = p.add_run()
        r2.text = body
        r2.font.name = "Calibri"
        r2.font.size = Pt(font_size)
        r2.font.color.rgb = C_MUTED if bold_prefix else C_TEXT
    return tb


def add_code_block(slide, left, top, width, height, filename_label, code_text, font_size=10.5):
    card = add_card(slide, left, top, width, height, fill_color=C_CODE_BG, border_color=RGBColor(0x2D, 0x33, 0x3B))
    # Header label
    hb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.10), Inches(width - 0.36), Inches(0.32))
    htf = hb.text_frame
    hp = htf.paragraphs[0]
    hp.text = filename_label
    hp.font.name = "Consolas"
    hp.font.size = Pt(10)
    hp.font.bold = True
    hp.font.color.rgb = C_CODE_ACC

    # Code body
    cb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.42), Inches(width - 0.36), Inches(height - 0.52))
    ctf = cb.text_frame
    ctf.word_wrap = True
    for idx, line in enumerate(code_text.strip("\n").split("\n")):
        p = ctf.paragraphs[0] if idx == 0 else ctf.add_paragraph()
        p.text = line
        p.font.name = "Consolas"
        p.font.size = Pt(font_size)
        p.font.color.rgb = C_CODE_FG
        p.space_after = Pt(1.5)
    return card


# ==============================================================================
# SLIDE 1: CAPA
# ==============================================================================
s1 = new_slide()
# Faixa lateral esquerda verde floresta
side_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.35), Inches(7.5))
side_bar.fill.solid()
side_bar.fill.fore_color.rgb = C_FOREST
side_bar.line.fill.background()

# Etiqueta superior
pill = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.85), Inches(0.95), Inches(4.4), Inches(0.45))
pill.adjustments[0] = 0.5
pill.fill.solid()
pill.fill.fore_color.rgb = RGBColor(0xE8, 0xF0, 0xEA)
pill.line.color.rgb = C_FOREST
ptf = pill.text_frame
pp = ptf.paragraphs[0]
pp.text = "INTELIGÊNCIA COMPUTACIONAL  •  PROJETO PRÁTICO"
pp.alignment = PP_ALIGN.CENTER
pp.font.name = "Calibri"
pp.font.size = Pt(11)
pp.font.bold = True
pp.font.color.rgb = C_FOREST

# Titulo principal
t1 = s1.shapes.add_textbox(Inches(0.85), Inches(1.65), Inches(7.3), Inches(2.2))
tf1 = t1.text_frame
tf1.word_wrap = True
p1 = tf1.paragraphs[0]
p1.text = "Bento 3D: Robô Social Mediador entre Idoso e Família"
p1.font.name = "Calibri"
p1.font.size = Pt(42)
p1.font.bold = True
p1.font.color.rgb = C_TEXT

p2 = tf1.add_paragraph()
p2.space_before = Pt(14)
p2.text = "Integração de LLMs Locais, Voz Natural (STT/TTS), Simulação 3D e Protótipo Físico com Arduino UNO R3 para Incentivo à Autorrevelação em Idosos"
p2.font.name = "Calibri"
p2.font.size = Pt(17)
p2.font.color.rgb = C_MUTED

# Card de metadados na parte inferior esquerda
add_card(s1, 0.85, 5.15, 7.1, 1.55)
add_bullets(
    s1, 1.08, 5.32, 6.7, 1.3,
    [
        ("Autores:", "Matheus Henrique e Lucas Denner"),
        ("Artigo Base:", "Noguchi, Kamide & Tanaka (Int. J. Social Robotics, 2023)"),
        ("Repositório:", "github.com/Umhenrique/robo-mediador-3d"),
    ],
    font_size=13.5,
    space_after=6,
)

# Card visual do Robo na direita
add_card(s1, 8.35, 1.0, 4.4, 5.7)
img_assembled = os.path.join(HW_DIR, "preview_3d_bento_montado.png")
if os.path.exists(img_assembled):
    # Usa a imagem renderizada do modelo 3D real
    s1.shapes.add_picture(img_assembled, Inches(8.5), Inches(2.0), width=Inches(4.1))
cap = s1.shapes.add_textbox(Inches(8.5), Inches(5.65), Inches(4.1), Inches(0.8))
ctf = cap.text_frame
ctf.word_wrap = True
cp = ctf.paragraphs[0]
cp.text = "Protótipo Type-B (Bento)\nModelagem CAD + Impressão 3D Bambu Lab P2S"
cp.alignment = PP_ALIGN.CENTER
cp.font.name = "Calibri"
cp.font.size = Pt(12)
cp.font.bold = True
cp.font.color.rgb = C_MUTED


# ==============================================================================
# SLIDE 2: PROBLEMA REAL E BASE CIENTIFICA
# ==============================================================================
s2 = new_slide(
    "1. O Problema Real e a Base Científica",
    "Fundamentado em Noguchi, Kamide & Tanaka (2023) — Universidade de Tsukuba / Nagoya",
    slide_num=2,
)

# Card Esquerda: O Problema
add_card(s2, 0.65, 1.45, 5.85, 5.3)
h2l = s2.shapes.add_textbox(Inches(0.9), Inches(1.65), Inches(5.3), Inches(0.45))
hp = h2l.text_frame.paragraphs[0]
hp.text = "Por que idosos escondem suas dores da família?"
hp.font.name = "Calibri"
hp.font.size = Pt(18)
hp.font.bold = True
hp.font.color.rgb = C_FOREST

add_bullets(
    s2, 0.9, 2.2, 5.35, 4.3,
    [
        ("Isolamento e Experiências de Perda:", "Idosos enfrentam 4 grandes eixos de perda: (1) Saúde física/mental, (2) Finanças, (3) Isolamento social e (4) Sentido de vida."),
        ("Aversão Intrapessoal:", "Medo de admitir fragilidades e ferir a própria autoimagem e orgulho (\"sentir-se inútil\")."),
        ("Aversão Interpessoal (FNE):", "Medo de atrapalhar a rotina corrida dos filhos ou sofrer julgamento negativo."),
        ("Falha dos canais diretos:", "Ligações e WhatsApp expõem o idoso diretamente, gerando alta ansiedade social e silêncio."),
    ],
    font_size=14,
    space_after=12,
)

# Card Direita: A Solucao Cientifica do Artigo
add_card(s2, 6.8, 1.45, 5.85, 5.3)
h2r = s2.shapes.add_textbox(Inches(7.05), Inches(1.65), Inches(5.3), Inches(0.45))
hpr = h2r.text_frame.paragraphs[0]
hpr.text = "O Achado de Tanaka et al. (2023) + Nossa Expansão"
hpr.font.name = "Calibri"
hpr.font.size = Pt(18)
hpr.font.bold = True
hpr.font.color.rgb = C_AMBER

add_bullets(
    s2, 7.05, 2.2, 5.35, 4.3,
    [
        ("Estudo 1 (N = 589 idosos):", "Análise Fatorial (EFA) agrupou 15 estilos de envio em 3 categorias: Solicitação de Suporte (Factor I), Ocultação/Sutil (Factor II) e Gravação Direta (Factor III)."),
        ("Estudo 2 (N = 36, HRI real):", "Quando o robô permite que o idoso escolha o tom da mensagem, a ansiedade social cai significativamente (p < 0.05) em comparação a um robô repetidor."),
        ("Nossa Contribuição com LLMs:", "Substituímos scripts fixos por uma LLM local em português brasileiro que aprofunda a conversa sem invadir, identifica a despedida, gera resumo estruturado e adapta o tom sob demanda."),
    ],
    font_size=14,
    space_after=12,
)


# ==============================================================================
# SLIDE 3: ARQUITETURA DO SISTEMA (PIPELINE)
# ==============================================================================
s3 = new_slide(
    "2. Arquitetura Completa do Sistema",
    "Pipeline ponta a ponta: da fala natural do idoso até a reação motora no robô físico",
    slide_num=3,
)

steps = [
    ("1. Voz Natural", "Microfone + VAD\n(Para sozinho após\n1,45s de silêncio)", C_AMBER),
    ("2. STT Local", "Whisper Small\n(ggml-small-q5_1)\n100% Privado", C_FOREST),
    ("3. Cérebro LLM", "Qwen2.5 (7B / 14B)\nDiálogo + JSON +\nResumo + 4 Tons", C_TEXT),
    ("4. Voz & Tela 3D", "Edge-TTS PT-BR\n(0 MB VRAM) +\nThree.js (6 DOFs)", C_AMBER),
    ("5. Robô Físico", "Web Serial API ->\nArduino UNO R3 ->\nServo SG90 + LED", C_FOREST),
]

x_pos = 0.55
for idx, (st_title, st_desc, st_col) in enumerate(steps):
    add_card(s3, x_pos, 1.75, 2.22, 2.65)
    # Faixa colorida no topo do card
    top_strip = s3.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x_pos), Inches(1.75), Inches(2.22), Inches(0.14))
    top_strip.fill.solid()
    top_strip.fill.fore_color.rgb = st_col
    top_strip.line.fill.background()

    tb = s3.shapes.add_textbox(Inches(x_pos + 0.12), Inches(2.02), Inches(1.98), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = st_title
    p.alignment = PP_ALIGN.CENTER
    p.font.name = "Calibri"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = st_col

    p2 = tf.add_paragraph()
    p2.space_before = Pt(12)
    p2.text = st_desc
    p2.alignment = PP_ALIGN.CENTER
    p2.font.name = "Calibri"
    p2.font.size = Pt(13)
    p2.font.color.rgb = C_MUTED

    if idx < len(steps) - 1:
        arr = s3.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x_pos + 2.28), Inches(2.92), Inches(0.24), Inches(0.26))
        arr.fill.solid()
        arr.fill.fore_color.rgb = C_MUTED
        arr.line.fill.background()
    x_pos += 2.52

# Box inferior explicando os 2 modos de execucao
add_card(s3, 0.55, 4.75, 12.2, 2.0)
add_bullets(
    s3, 0.85, 4.95, 11.6, 1.65,
    [
        ("Modo 1 — 100% Local (Privacidade Máxima):", "Roda em PC doméstico com até 6 GB de VRAM (KoboldCpp + Node.js em localhost:3030), com fallback de voz offline caso a internet caia."),
        ("Modo 2 — Nuvem Gratuita (Google Colab + Web Serial API):", "GPU Tesla T4 (15 GB VRAM) rodando modelo de 14B com 12K de contexto, exposto via Cloudflare Tunnel HTTPS para celular/PC, controlando o Arduino USB local diretamente pelo navegador Chrome/Edge."),
        ("Interface Acessível para Idosos:", "Design minimalista de alto contraste, foco em uma etapa por vez, parada automática de gravação por silêncio e aprovação explícita do recado antes de qualquer envio."),
    ],
    font_size=13.5,
    space_after=8,
)


# ==============================================================================
# SLIDE 4: ESCOLHA DOS MODELOS DE IA E POR QUE OS ESCOLHEMOS
# ==============================================================================
s4 = new_slide(
    "3. Modelos de IA Escolhidos e Justificativa Técnica",
    "Equilíbrio entre privacidade, fluência em Português Brasileiro, JSON estruturado e limite de VRAM",
    slide_num=4,
)

rows, cols = 5, 4
tbl_shape = s4.shapes.add_table(rows, cols, Inches(0.65), Inches(1.5), Inches(12.0), Inches(3.8))
tbl = tbl_shape.table
tbl.columns[0].width = Inches(2.3)
tbl.columns[1].width = Inches(3.2)
tbl.columns[2].width = Inches(1.8)
tbl.columns[3].width = Inches(4.7)

headers = ["Módulo", "Modelo Escolhido", "Uso de VRAM", "Por que escolhemos este modelo?"]
data_rows = [
    ["LLM Local\n(PC até 6 GB)", "Qwen2.5-7B-Instruct\n(GGUF Q4_K_M)", "~4,5 GB VRAM", "Melhor desempenho em PT-BR na faixa de 7B, excelente aderência a JSON estruturado e cabe com folga em GPUs de 6–8 GB."],
    ["LLM Colab\n(GPU T4 15 GB)", "Qwen2.5-14B-Instruct\n(Q4_K_M + 12K ctx)", "~11,2 GB VRAM\n(c/ KV Q8)", "Aproveita os 15 GB do Colab com contexto de 12.288 tokens (--quantkv 1 + FlashAttention) para análises psicológicas mais ricas."],
    ["STT (Voz -> Texto)", "Whisper Small\n(ggml-small-q5_1.bin)", "~0,3 GB VRAM", "Roda embutido no KoboldCpp. Reconhece sotaques e falas pausadas de idosos brasileiros sem enviar áudios médicos para a nuvem."],
    ["TTS (Texto -> Voz)", "msedge-tts (Thalita)\n+ Web Speech Fallback", "0 MB VRAM", "Voz neural brasileira extremamente natural sem consumir nada da GPU, com fallback automático para voz offline do sistema."],
]

for c_idx, h in enumerate(headers):
    cell = tbl.cell(0, c_idx)
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_FOREST
    p = cell.text_frame.paragraphs[0]
    p.text = h
    p.font.name = "Calibri"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

for r_idx, row_vals in enumerate(data_rows, start=1):
    for c_idx, val in enumerate(row_vals):
        cell = tbl.cell(r_idx, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_WHITE if r_idx % 2 == 1 else RGBColor(0xF8, 0xF8, 0xF6)
        p = cell.text_frame.paragraphs[0]
        p.text = val
        p.font.name = "Calibri"
        p.font.size = Pt(12)
        p.font.bold = (c_idx == 0)
        p.font.color.rgb = C_TEXT if c_idx < 3 else C_MUTED

# Destaque inferior sobre privacidade e LGPD
add_card(s4, 0.65, 5.55, 12.0, 1.2)
add_bullets(
    s4, 0.9, 5.72, 11.5, 0.9,
    [
        ("Por que LLM Local (KoboldCpp / GGUF) em vez de API paga?", "Relatos de idosos envolvem dados sensíveis de saúde, finanças e vulnerabilidade emocional. Rodar o modelo quantizado em 4-bit localmente elimina custos por token e garante privacidade e conformidade ética."),
    ],
    font_size=13.5,
    space_after=4,
)


# ==============================================================================
# SLIDE 5: CODIGO-CHAVE 1 — DIALOGO EMPATICO E DETECCAO DE DESPEDIDA
# ==============================================================================
s5 = new_slide(
    "4. Código-Chave: Diálogo Empático e Detecção de Despedida",
    "Como a IA conduz a conversa sem ser invasiva e decide sozinha a hora de gerar o resumo",
    slide_num=5,
)

code_chat = """// POST /api/chat — Saida JSON estruturada em 1 unica chamada ao LLM local
const farewellRegex = /\\b(tchau|vou descansar|vou dormir|por hoje é só|
  já falei tudo|obrigado por ouvir|pode mandar a mensagem)\\b/i;

// System Prompt (diretrizes de conversa + controle motor 3D/Arduino):
// 1. Nao inventar nomes; fazer no maximo UMA pergunta leve por turno
// 2. Proibido iniciar frases com muletas roboticas ("Entendo...", "Compreendo...")
// 3. Retornar JSON estrito sincronizando voz, emocao e gesto:
{
  "reply": "Poxa, dormir só quatro horas cansa demais...",
  "emotion": "empathetic",
  "gesture": "nod_gentle" | "lean_serious" | "wave_farewell",
  "detectedTopic": "saude" | "financas" | "isolamento" | "sentido_vida",
  "disclosureDepth": 1..5,
  "shouldEndConversation": true | false
}"""

add_code_block(s5, 0.65, 1.48, 7.35, 5.25, "src/server.js  —  Endpoint /api/chat", code_chat, font_size=10.5)

add_card(s5, 8.25, 1.48, 4.4, 5.25)
add_bullets(
    s5, 8.48, 1.7, 3.95, 4.8,
    [
        ("Sincronia em 1 Chamada:", "Em vez de fazer 3 chamadas lentas à LLM, um único JSON traz a fala do robô, a emoção, o gesto motor e o diagnóstico do tópico."),
        ("Detecção Híbrida de Despedida:", "Combina avaliação semântica do contexto pela LLM com expressão regular (regex) para detectar despedidas e acionar automaticamente o resumo."),
        ("Filtro Anti-Muleta:", "Pós-processamento remove cacoetes como \"Entendo, ...\" caso o modelo tente repeti-los, deixando o diálogo natural em PT-BR."),
        ("Resiliência de Parse:", "A função extractJSON() recupera JSONs mesmo se o modelo gerar blocos markdown ou texto extra."),
    ],
    font_size=13,
    space_after=10,
)


# ==============================================================================
# SLIDE 6: CODIGO-CHAVE 2 — ANALISE DO LOG E OS 4 TONS DO ARTIGO
# ==============================================================================
s6 = new_slide(
    "5. Código-Chave: Resumo Estruturado e Modulação de Tom",
    "Aplicação direta dos Fatores EFA/ANOVA de Noguchi, Kamide & Tanaka (2023)",
    slide_num=6,
)

code_analyze = """// POST /api/analyze — Analisa o log inteiro e gera 4 tons para a FAMILIA
"messageOptions": {
  "concealing_speculation": {   // Factor II (Opcao 1 - Sutil)
    "robotAttitude": "serious",
    "text": "Oi família, aqui é o Bento. Pode ser impressão minha, mas
             notei que ele anda muito cansado com a rotina..."
  },
  "requesting_support_direct": { // Factor I (Opcoes 4, 9 e 11 - Apoio)
    "robotAttitude": "anxious_care",
    "text": "Conversando hoje, percebi que ele está dormindo só 4h por
             noite. Você poderia ligar e dar um apoio especial hoje?"
  },
  "concealing_common": { ... },  // Factor II (Opcao 2 - Indireto/Leve)
  "recording_faithful": { ... }  // Factor III (Opcoes 13/14 - Direto)
}
// POST /api/refine-message -> Reescreve no tom pedido por voz pelo idoso"""

add_code_block(s6, 0.65, 1.48, 7.35, 5.25, "src/server.js  —  Endpoints /api/analyze e /api/refine-message", code_analyze, font_size=10.5)

add_card(s6, 8.25, 1.48, 4.4, 5.25)
add_bullets(
    s6, 8.48, 1.7, 3.95, 4.8,
    [
        ("Relatório Transparente:", "Antes de enviar qualquer coisa, o idoso vê o tema identificado, o resumo executivo e a lista de dores extraídas do log."),
        ("Proteção da Autoimagem:", "No modo Sutil (Concealing), o robô assume a autoria da observação para proteger o orgulho do idoso."),
        ("Mudança de Tom por Voz:", "O idoso pode alternar com 1 clique entre os 4 tons ou falar livremente (\"deixe mais carinhoso\", \"não alarme minha filha\")."),
        ("Aprovação Obrigatória:", "Nenhuma mensagem sai sem o consentimento explícito do idoso (botão Enviar para a Família)."),
    ],
    font_size=13,
    space_after=10,
)


# ==============================================================================
# SLIDE 7: CODIGO-CHAVE 3 — VOZ NATURAL (VAD) E COMPATIBILIDADE MOBILE
# ==============================================================================
s7 = new_slide(
    "6. Código-Chave: Escuta Natural (VAD) e Áudio Multiplataforma",
    "Experiência sem atrito para idosos: falar e parar naturalmente, tanto no PC quanto no celular",
    slide_num=7,
)

code_vad = """// Deteccao Automatica de Silencio (VAD) via Time-Domain RMS
analyser.getByteTimeDomainData(timeData);
let sumSquares = 0;
for (let i = 0; i < timeData.length; i++) {
  const norm = (timeData[i] - 128) / 128.0;
  sumSquares += norm * norm;
}
const rms = Math.sqrt(sumSquares / timeData.length);

if (rms > 0.022) {
  hasSpoken = true;
  lastSpeechTime = now;
} else if (hasSpoken && now - lastSpeechTime > 1450) {
  recorder.stop(); // Para naturalmente apos 1,45s de silencio!
}

// Reproducao via Web Audio API persistente (burla bloqueio de autoplay
// assincrono no Chrome Android e Safari iOS apos o fetch do TTS)
const decoded = await ttsAudioCtx.decodeAudioData(arrayBuffer);
source.buffer = decoded; source.start(0);"""

add_code_block(s7, 0.65, 1.48, 7.35, 5.25, "public/app.js  —  VAD por Silêncio + Resampling 16kHz + Web Audio", code_vad, font_size=10.5)

add_card(s7, 8.25, 1.48, 4.4, 5.25)
add_bullets(
    s7, 8.48, 1.7, 3.95, 4.8,
    [
        ("Sem \"Toque para Concluir\":", "O algoritmo calcula a energia RMS do microfone a cada 90ms e encerra a gravação sozinho após 1,45s de pausa natural."),
        ("Resampling no Cliente:", "Converte a taxa nativa do microfone (44,1/48 kHz) para WAV PCM 16 kHz Mono direto no navegador antes de enviar ao Whisper."),
        ("Solução Mobile (iOS/Android):", "Um AudioContext único destravado no primeiro toque mantém permissão de saída de áudio mesmo após chamadas assíncronas à IA."),
        ("Animação Sincronizada:", "A onda sonora e os movimentos do Bento 3D param instantaneamente no evento source.onended."),
    ],
    font_size=13,
    space_after=10,
)


# ==============================================================================
# SLIDE 8: CODIGO-CHAVE 4 — WEB SERIAL API E FIRMWARE ARDUINO UNO R3
# ==============================================================================
s8 = new_slide(
    "7. Código-Chave: Integração Nuvem-Hardware (Web Serial + Arduino)",
    "Como o Google Colab na nuvem controla o Arduino UNO R3 plugado no USB local em tempo real",
    slide_num=8,
)

code_webserial = """// public/app.js — Ponte Web Serial API (Chrome/Edge -> Porta COM USB)
const port = await navigator.serial.requestPort();
await port.open({ baudRate: 9600 });
await webSerialWriter.write("G:nod\\n"); // Colab -> Navegador -> Arduino!

// hardware_3d/arduino/bento_uno_r3/bento_uno_r3.ino (Master Kit UNO R3)
void moveSmooth(int targetAngle, int stepDelayMs) {
  targetAngle = constrain(targetAngle, 55, 125);
  while (currentAngle != targetAngle) {
    currentAngle += (currentAngle < targetAngle) ? 1 : -1;
    neckServo.write(currentAngle); // Rampa suave sem trancos no SG90
    delay(stepDelayMs);
  }
}
// Pinos: D9=Servo SG90 | D10/D11/D6=LED RGB | D2=Botao Falar | D8=Buzzer"""

add_code_block(s8, 0.65, 1.48, 7.55, 5.25, "Web Serial API (Browser)  +  Firmware Arduino UNO R3 (.ino)", code_webserial, font_size=10.5)

add_card(s8, 8.45, 1.48, 4.2, 5.25)
add_bullets(
    s8, 8.68, 1.7, 3.75, 4.8,
    [
        ("Colab + Robô Físico:", "Graças ao HTTPS do Cloudflare Tunnel e à Web Serial API, basta clicar em \"Conectar Arduino USB\" no navegador para controlar o robô sem rodar LLM no PC do laboratório."),
        ("Movimento Suave (moveSmooth):", "Em vez de saltos bruscos, o servo SG90 percorre grau a grau com atraso calibrado, imitando os servos silenciosos do artigo."),
        ("Comunicação Bidirecional:", "O navegador envia gestos (G:nod, G:serious, G:wave) e o Arduino pode enviar eventos físicos (BTN:TALK, BTN:TONE, EVT:PRESENCE)."),
    ],
    font_size=13,
    space_after=10,
)


# ==============================================================================
# SLIDE 9: MODELAGEM 3D PARAMETRICA E IMPRESSAO NA BAMBU LAB P2S
# ==============================================================================
s9 = new_slide(
    "8. Protótipo Físico: CAD Paramétrico e Impressão 3D (Bambu Lab P2S)",
    "Peças 100% sólidas (Watertight) geradas em Python (trimesh + manifold3d) para o Master Kit Arduino",
    slide_num=9,
)

# Card esquerda: Raio-X 3D
add_card(s9, 0.65, 1.48, 6.2, 5.25)
img_xray = os.path.join(HW_DIR, "diagrama_onde_encaixa_arduino_e_servo.png")
if os.path.exists(img_xray):
    s9.shapes.add_picture(img_xray, Inches(0.8), Inches(1.65), width=Inches(5.9))
add_bullets(
    s9, 0.85, 4.55, 5.8, 2.0,
    [
        ("Engenharia sob medida:", "Berço interno no pescoço (24,2 x 13,4 mm) calibrado para o Micro Servo SG90, encaixe universal em cruz na cabeça e furo de 5,5 mm no peito para LED."),
        ("Impressão na Bambu Lab P2S:", "PLA Branco, camada 0.20mm, 15% Infill (~45g na cabeça, usando menos de 10% do torque do SG90)."),
    ],
    font_size=12.5,
    space_after=6,
)

# Card direita: Miniatura Brinde 5cm
add_card(s9, 7.1, 1.48, 5.55, 5.25)
img_mini = os.path.join(HW_DIR, "preview_3d_mini_bento_5cm_brinde.png")
if os.path.exists(img_mini):
    s9.shapes.add_picture(img_mini, Inches(7.25), Inches(1.85), width=Inches(5.25))
add_bullets(
    s9, 7.3, 4.55, 5.15, 2.0,
    [
        ("Mini Bento 5 cm (Brinde):", "Versão em peça única totalmente sólida com geometria Support-Free (braços fundidos a 45°), sem precisar de suportes na impressão."),
        ("Produção em Lote:", "6 unidades de 5 cm impressas juntas na Bambu Lab P2S levam ~1h20 e gastam apenas ~48g de PLA."),
    ],
    font_size=12.5,
    space_after=6,
)


# ==============================================================================
# SLIDE 10: DEMONSTRACAO AO VIVO E CONCLUSAO
# ==============================================================================
s10 = new_slide(
    "9. Roteiro da Demonstração ao Vivo e Conclusão",
    "Validação prática integrada: Voz + LLM Local/Colab + Simulação 3D + Robô Físico",
    slide_num=10,
)

add_card(s10, 0.65, 1.55, 6.2, 4.9)
h10 = s10.shapes.add_textbox(Inches(0.9), Inches(1.75), Inches(5.7), Inches(0.45))
hp10 = h10.text_frame.paragraphs[0]
hp10.text = "O que vamos demonstrar agora em sala:"
hp10.font.name = "Calibri"
hp10.font.size = Pt(18)
hp10.font.bold = True
hp10.font.color.rgb = C_FOREST

add_bullets(
    s10, 0.9, 2.3, 5.7, 3.9,
    [
        ("Passo 1 — Conexão USB:", "Conectar o Bento físico (Arduino UNO R3) ao navegador via Web Serial API."),
        ("Passo 2 — Conversa Natural:", "Falar por voz sobre uma preocupação cotidiana (saúde, cansaço ou saudade) e ver a parada automática por silêncio + aceno do robô."),
        ("Passo 3 — Despedida Automática:", "Encerrar a conversa naturalmente e observar a geração do Relatório Estruturado."),
        ("Passo 4 — Controle de Tom:", "Alternar entre o tom Sutil (Observação do Bento) e Pedir Apoio, ajustar por voz e aprovar o envio para a família."),
    ],
    font_size=14,
    space_after=11,
)

add_card(s10, 7.15, 1.55, 5.5, 4.9)
h10r = s10.shapes.add_textbox(Inches(7.4), Inches(1.75), Inches(5.0), Inches(0.45))
hp10r = h10r.text_frame.paragraphs[0]
hp10r.text = "Principais Resultados e Próximos Passos"
hp10r.font.name = "Calibri"
hp10r.font.size = Pt(18)
hp10r.font.bold = True
hp10r.font.color.rgb = C_AMBER

add_bullets(
    s10, 7.4, 2.3, 5.0, 3.9,
    [
        ("Baixo Custo e Privacidade:", "Hardware acessível (Arduino UNO + SG90 + PLA) aliado a LLM open-weights local em português."),
        ("Alinhamento Científico:", "Implementa na prática a modulação de mensagens que comprovadamente reduz a ansiedade social em idosos."),
        ("Trabalhos Futuros:", "Integração direta com API do WhatsApp para a família, sensores biométricos e testes de usabilidade com idosos no Brasil."),
        ("Código Aberto:", "github.com/Umhenrique/robo-mediador-3d"),
    ],
    font_size=14,
    space_after=11,
)

prs.save(OUT_PPTX)
print(f"[OK] Apresentacao PowerPoint gerada com sucesso: {OUT_PPTX}")
