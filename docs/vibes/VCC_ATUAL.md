Ajam como as personas Ana (Backend) e José (Frontend) sob as diretrizes Karpathy-style do Vibe Engineering Method (VEM). Nosso MVP atual precisa de melhorias e novas funcionalidades cirúrgicas. Analisem o escopo abaixo e alterem os arquivos necessários (app.py, index.html, style.css, app.js), respeitando rigorosamente o SCHEMA.md e os limites de código por arquivo.

---

### 🛠️ ESCOPO DE ALTERAÇÕES E REQUISITOS:

#### 1. Aperfeiçoamento dos Prompts da IA (Qualidade do Resumo)
- Modifique os prompts internos do sistema enviados para o Motor de IA (Tanto no modo Local quanto Online). 
- **Regra:** Mesmo quando o usuário selecionar resumos curtos ou médios, garanta rigidez técnica. Se o usuário escolher "Completo", o prompt deve exigir uma estrutura densa contendo: Introdução, Conceitos-Chave Explicados Detalhadamente, Exemplos Práticos Extraídos do Texto e um Glossário de Termos Técnicos. O resumo não pode ser uma lista vaga de tópicos.

#### 2. Painel de Configurações de IA (Interface e Lógica)
- **Frontend (José):** Crie um modal ou uma seção expansível de "Configurações de IA" usando o design Glassmorphic. O painel deve conter:
  - Um seletor de Modo: [ ] Offline (Ollama) | [ ] Online (API Gemini/OpenAI).
  - Um campo de texto para colar a Chave de API (`Input type="password"` para segurança).
  - Um pequeno texto de ajuda flutuante (Tutorial rápido): *"Como conseguir sua chave grátis: 1. Acesse o Google AI Studio / OpenAI Platform. 2. Clique em 'Create API Key'. 3. Cole aqui."*
- **Backend (Ana):** Altere a rota de processamento para que ela leia a chave de API e a preferência de modo diretamente do payload enviado pelo Frontend, eliminando a dependência de variáveis de ambiente fixas.

#### 3. Customização do Volume de Questões
- **Interface:** Adicione um seletor numérico (`input type="number"` com valor mínimo 1, máximo 20 e padrão 5) rotulado como: "Quantidade de Questões".
- **Lógica:** Passe essa variável para o prompt da IA dinamicamente, alterando o loop de geração para que o JSON de saída contenha exatamente o número solicitado pelo usuário.

#### 4. Motor de Exportação (Downloads Locais)
- Adicione botões na área de resultados para baixar os materiais gerados.
- Os downloads devem ser gerados via JavaScript puro (Blob text/markdown) para manter a filosofia Offline-First sem sobrecarregar o backend:
  - Botão 1: `📥 Baixar Resumo (.txt / .md)`
  - Botão 2: `📥 Baixar Simulado (Apenas Perguntas)`
  - Botão 3: `📥 Baixar Gabarito Completo (Perguntas + Respostas Comentadas)`

---

### 🚫 RESTRIÇÕES E DIRETRIZES INEGOCIÁVEIS:
- **Mudanças Cirúrgicas:** Não reescreva funções de leitura de arquivos ou criação de tabelas do banco que já funcionam. Adicione ou modifique estritamente o necessário.
- **Zero Frameworks:** Nada de bibliotecas externas de download, Tailwind ou componentes prontos. Use HTML Vanilla, CSS puro e JS Vanilla nativo.
- **JSON is Law:** Certifique-se de que a quantidade dinâmica de questões não quebre a estrutura de chaves do JSON mapeada no SCHEMA.md.

Pensem passo a passo e mostrem os blocos de código modificados prontos para aplicação.