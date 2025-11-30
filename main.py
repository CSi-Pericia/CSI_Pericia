import gspread  # Biblioteca para acessar Google Sheets

# Link da planilha pública do Google Forms / Sheets
SPREADSHEET_URL = 'https://docs.google.com/spreadsheets/d/1vXkkvdwLYnqldQcqB6ZTup00FUfAtX9Xwp8UkipkH6U/edit?usp=drive_link'

# Conecta à planilha pública (não precisa de credenciais)
gc = gspread.public()

# Abre a planilha pelo link
sh = gc.open_by_url(SPREADSHEET_URL)

# Seleciona a primeira aba
worksheet = sh.sheet1

# Lê todas as linhas da planilha
rows = worksheet.get_all_records()

# Para cada linha da planilha, captura os dados
for row in rows:
    nome_usuario = row['Nome']  # Ajuste para o nome da coluna exata da planilha
    whatsapp = row['WhatsApp']  # Ajuste conforme coluna
    link_paradigma = row['Imagem Paradigma']  # Ajuste conforme coluna
    link_questionada = row['Imagem Questionada']  # Ajuste conforme coluna

    # Apenas para conferência no console
    print(f'Usuário: {nome_usuario}')
    print(f'WhatsApp: {whatsapp}')
    print(f'Link Paradigma: {link_paradigma}')
    print(f'Link Questionada: {link_questionada}')
    print('---')
