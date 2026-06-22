# 📊 SCHEMA.md: Constituição dos Dados e Contratos de API

## 📑 1. Identificação do Modelo

**Projeto:** Plataforma de Estudo Orientada por IA
**Arquiteta de Dados:** Ana (Backend)  
**Revisora:** Maria (Conformidade/LGPD)  
**Versão:** 1.0  

---

## 🏛️ 2. Entidades e Atributos (The Law)

*Esta tabela define os campos que serão persistidos no banco de dados SQLite local. Nenhuma implementação pode adicionar campos "enfeite" fora desta lista.*

### 📚 Tabela: `materias`
| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key | Identificador único da matéria/tópico. |
| `nome_materia` | String | Not Null | Nome do tópico de estudo (ex: "História do Brasil"). |
| `timestamp` | DateTime | Default: NOW | Data de criação do bloco de estudos. |

### 📄 Tabela: `arquivos_indexados`
| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key | Identificador do arquivo. |
| `materia_id` | Integer | Foreign Key | Vinculado à tabela `materias`. |
| `nome_arquivo` | String | Not Null | Nome original do arquivo (ex: "aula_01.pdf"). |
| `tipo_arquivo` | String | Not Null | Extensão do arquivo (PDF, DOCX, MP3). |
| `caminho_local` | String | Not Null | Caminho absoluto onde o arquivo foi temporariamente armazenado. |

### 🧠 Tabela: `resultados_estudo`
| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key | Identificador do resultado. |
| `materia_id` | Integer | Foreign Key | Vinculado à tabela `materias`. |
| `resumo_conteudo` | Text | Not Null | O texto estruturado do resumo gerado pela IA. |
| `perguntas_json` | Text (JSON) | Not Null | Array contendo as perguntas e chaves de resposta geradas. |

---

## 📜 3. Contrato de API (JSON is Law)

*Este é o formato exato que as requisições e respostas devem seguir para garantir o funcionamento Offline-First.*

### 📥 Entrada (POST /api/registrar)

```json
{
  "nome_materia": "Arquitetura de Computadores",
  "configuracao": {
    "tamanho_resumo": "longo",
    "tipo_perguntas": "multipla_escolha"
  }
}
```

### 📤 Saída (GET /api/presencas)

```json
{
  "id": 1,
  "nome_materia": "Arquitetura de Computadores",
  "resumo": "Conteúdo resumido aqui...",
  "perguntas": [
    {
      "id": 1,
      "enunciado": "O que é a memória Cache?",
      "opcoes": ["A", "B", "C", "D"],
      "resposta_correta": "A"
    }
  ]
}
```

---

## 🛡️ 4. Regras de Integridade e Validação

1. **Unicidade:** Um aluno não pode registrar presença duas vezes no mesmo `evento_id`.
2. **Minimização (LGPD):** Não é permitida a coleta de CPF, telefone ou endereço nesta fase do MVP para respeitar a privacidade por design.
3. **Segurança:** A rota de consulta da Ana (`/api/presencas`) exige o Header `X-Admin-Token` definido no `PROMPTS.md`.

---

## 🛂 5. Protocolo de Governança para Agentes

- **Ana (Backend):** Você está proibida de criar migrações de banco ou rotas que retornem dados fora deste esquema. Use nomes descritivos em português conforme este documento.
- **José (Frontend):** Seus `inputs` no `index.html` e os nomes de chaves no `fetch()` devem ser idênticos aos nomes dos campos desta constituição.
- **Maria (Auditora):** Reprove qualquer código que introduza campos não documentados ou que viole a regra de minimização de dados.

---

### 💡 Por que este arquivo é vital?

O `SCHEMA.md` elimina o **Vibe Coding** desordenado onde a IA "adivinha" os nomes das colunas. Ele funciona como o alicerce técnico que permite que o frontend e o backend sejam construídos em paralelo com a certeza de que "conversarão" a mesma língua.
