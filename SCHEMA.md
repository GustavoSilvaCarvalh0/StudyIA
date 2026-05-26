# 📊 SCHEMA.md: Constituição dos Dados e Contratos de API

## 📑 1. Identificação do Modelo

**Projeto:** Sistema de Registro de Presença Offline-First  
**Arquiteta de Dados:** Ana (Backend)  
**Revisora:** Maria (Conformidade/LGPD)  
**Versão:** 1.0  

---

## 🏛️ 2. Entidades e Atributos (The Law)

*Esta tabela define os campos que serão persistidos no banco de dados SQLite local. Nenhuma implementação pode adicionar campos "enfeite" fora desta lista.*

### 👤 Tabela: `presencas`

| Campo | Tipo | Restrição | Descrição |
| :--- | :--- | :--- | :--- |
| `id` | Integer | Primary Key | Identificador único autoincremento. |
| `evento_id` | String | Not Null | Identificador da palestra ou aula vinculada. |
| `aluno_nome` | String | Not Null | Nome completo preenchido pelo João. |
| `aluno_email` | String | Not Null | E-mail acadêmico validado. |
| `aluno_matricula` | String | Not Null | Número de matrícula (apenas dígitos). |
| `status` | String | Default: 'PRESENTE' | Estado do registro para controle da Ana. |
| `timestamp` | DateTime | Default: NOW | Data e hora automática do registro. |

---

## 📜 3. Contrato de API (JSON is Law)

*Este é o formato exato que as requisições e respostas devem seguir para garantir o funcionamento Offline-First.*

### 📥 Entrada (POST /api/registrar)

```json
{
  "evento_id": "string",
  "aluno_nome": "string",
  "aluno_email": "string",
  "aluno_matricula": "string"
}
```

### 📤 Saída (GET /api/presencas)

```json
[
  {
    "id": 1,
    "aluno_nome": "João Silva",
    "status": "PRESENTE",
    "timestamp": "2026-05-25T19:54:00Z"
  }
]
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
