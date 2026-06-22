# 01-NORTH_STAR.md: Intenção e Limites do Projeto

## 🎯 1. Intenção Central (The North Star)

Uma única frase que define o sucesso absoluto do projeto.

R:Programa de estudo orientado por IA. Associar diversos tipos de arquivos para transformar em um resumo e apresentar com atividades para estudo.

## 😫 2. O Problema Real (A Dor)

Qual é a dor do mundo real que estamos resolvendo?
R:Reunir informações para focar no que é importante para o estudo.

## 👥 3. Público-Alvo (As Personas)

O sistema é desenhado para atender às necessidades do público geral:

R:Deve ser simples e intuitivo sem a necessidade de configurar, já vai vir um uma configuração otimizada, mas com a opção de alternar caso o usuario queira.



## 🔍 4. Checklist de Descoberta (5 Questões)

Critérios fundamentais que a IA deve respeitar ao propor soluções:
Fonte do Dado: O próprio celular ou computador do usuario via navegador (web).
Entrega: Persistência imediata em banco de dados local e visibilidade para o gestor.
Regra de Ouro: O sistema não deve depender de um humano dizendo o que ele fazer.
Resiliência: Deve funcionar 100% offline se o roteador local perder acesso à internet.
Interface: Design Glassmorphism, premium e focado em dispositivos móveis.

## 🚫 5. Limites e Fora de Escopo

Para evitar o "scope creep" e manter a simplicidade Karpathy-style.
NÃO faremos login por redes sociais (Google/Facebook).
NÃO criaremos aplicativos para lojas (App Store/Play Store).
NÃO utilizaremos biometria facial ou reconhecimento de voz.
NÃO utilizaremos frameworks pesados (React/Vue) se o HTML Vanilla resolver.

## ⚖️ 6. Mindset de Simplicidade (Karpathy Style)

Este projeto segue a Regra 80/20: 80% do valor operacional será entregue com 20% do código.
Foco: Um formulário web simples (Arquivos para indexar, Opções de output para o resumo e pergutas em pdf,docx) e um checkbox de LGPD entrega todo o valor necessário para o MVP.

### 🛂 Instrução para a IA

"Antes de iniciar a Fase 2 (Requisitos), leia este arquivo. Qualquer funcionalidade sugerida que fira os limites do Item 5 ou o Mindset do Item 6 deve ser descartada imediatamente".
