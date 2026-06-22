# 📑 VCC: Conexão com o Motor de IA

## 🎯 1. Objetivo Prático da Sessão
- Conectar a função `chamar_ia()` no `app.py` a um modelo de IA (local ou API leve) para gerar o resumo e o JSON de perguntas.

## 🔀 2. Divisão de Trabalho
- **Ana (Backend):** Implementar a chamada de API/modelo local, estruturar o prompt do sistema para garantir que a IA retorne o formato do `SCHEMA.md` e salvar o resultado no SQLite[cite: 5, 10].
- **José (Frontend):** Garantir que a área de resultados exiba o resumo formatado e o simulado interativo com as perguntas recebidas[cite: 3, 6].

## ✅ 3. Critério de Sucesso
- Ao clicar em "Gerar Material", o sistema não exibe mais "transcrição pendente" ou "motor não conectado", mas sim o resumo real e as perguntas na tela[cite: 2, 6].