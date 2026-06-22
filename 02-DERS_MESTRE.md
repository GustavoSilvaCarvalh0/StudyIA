# 📝 02-DERS_MESTRE.md: Especificação Mestre de Requisitos

## 📑 1. Identificação e Controle de Versão

- **Projeto:** Sistema de Registro de Presença Offline-First.
- **Versão:** 1.0 (Baseada no VEM).
- **Responsáveis:** Equipe de Engenharia.
- **Histórico:** Consolidação inicial pós-North Star.

---

## 🎯 2. Visão Geral e Escopo

- **Objetivo Central:** Programa de estudo orientado por IA para otimizar o estudo.
- **Público-Alvo:** Publico geral em busca de acelerar o aprendizado.
- **Fora de Escopo:** Aplicativos nativos, login social e biometria (Princípio Karpathy contra o *bloat*).

---

## 👥 3. Requisitos de Usuário (RU)

*Descrições abstratas das necessidades, escritas em linguagem natural para stakeholders.*

- **RU01:** O usuario deseja apenas fazer um resumo de uma materia e gerar perguntas
- **RU02:** o usarios deseja fazer um resumo de uma materia e gerar perguntas com base em diversas fontas locais e online, arquivos docx,pdf,audios das aulas, informações da web de uma materia em especifico.
---

## ⚙️ 4. Requisitos de Sistema (RS)

*Detalhamento técnico das funções para orientar a implementação pela IA.*

- **RS01:** O sistema deve validar se or arquivos indexados pelo usuario são compativeis
- **RS02:** O motor de persistência deve uma IA local leve para realizar todo o processo.

---

## ✅ 5. Requisitos Funcionais (RF) e Priorização

*Funcionalidades específicas mapeadas por prioridade.*

| ID | Descrição do Requisito | Tipo | Prioridade | Critério de Aceite (Sucesso) |
| :--- | :--- | :--- | :--- | :--- |
| **RF01** | Capturar dados via web simples. | RS | **Essencial** | Usuario preenche em < 15s e salva. |
| **RF02** | IA Gera resumo e perguntas sobre o assunto. | RS | **Essencial** | Arquivo gerado com cabeçalhos `resumo, perguntas, respostas`. |
| **RF03** | Escolha de outras IA possivelmente online para acelerar o processo em hardware lento  | RS | **Desejável** |

> **Legenda de Prioridade:**
>
> - **Essencial:** Imprescindível para o funcionamento básico (Regra 80/20).
> - **Importante:** O sistema opera sem ele, mas com lacunas de controle.
> - **Desejável:** Funcionalidades acessórias para versões futuras (Giro do PDCA).

---

## 📏 6. Regras de Negócio (RN)

*Restrições que controlam a operação e a integridade do sistema.*

| ID | Descrição da Regra | Requisito Relacionado |
| :--- | :--- | :--- |
| **RN01** | Não pode forncer o mesmo arquivo mais de uma vez. |
| **RN02** | O campo de arquivos fornecidos pelo usuario dever ter pelo menos um arquivo suportado para o programa seguir.  | RS01 |

---

## 🛡️ 7. Requisitos Não Funcionais (RNF)

*Atributos de qualidade seguindo o modelo **FURPS**.*

| ID | Nome / Atributo | Categoria | Prioridade | Descrição Técnica |
| :--- | :--- | :--- | :--- | :--- |
| **RNF01** | Latência Zero | Performance | **Essencial** | Resposta das APIs em menos de 2s em rede local. |
| **RNF02** | Acessibilidade AAA | Usabilidade | **Importante** | Seguir princípios **POUR** (WCAG). |
| **RNF03** | Offline-First | Confiabilidade | **Essencial** | Funcionar 100% sem dependência de internet ou CDNs. |

---

## ⚖️ 8. Diretrizes Karpathy de Implementação (VEM)

*Instruções comportamentais inegociáveis para a IA José e Ana.*

1. **Pense antes de codar:** Defina as dependências de parsing (ex: `pypdf`, `python-docx`) de forma limpa no backend.
2. **Simplicidade Radical:** Use JavaScript Vanilla para o upload assíncrono e atualização da interface de leitura de resumos.
3. **Mudanças Cirúrgicas:** Não altere a lógica de persistência local ao adicionar suporte a novos formatos de arquivo.

---

## 🔗 9. Matriz de Rastreabilidade Simples

*Mapeamento para garantir que nenhum objetivo do North Star foi esquecido.*

- **RU01** → RF01, RNF01, RN01.
- **RU02** → RF02, RS02, RN02.

---

**💡 Instrução para a IA:** Se durante o desenvolvimento for solicitada uma função que não esteja listada neste documento, você deve "empurrar de volta" (*push back*) citando a soberania do DERS e da Regra 80/20.
