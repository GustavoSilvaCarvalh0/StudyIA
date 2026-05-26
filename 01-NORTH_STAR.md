# 01-NORTH_STAR.md: Intenção e Limites do Projeto

## 🎯 1. Intenção Central (The North Star)

Uma única frase que define o sucesso absoluto do projeto.

R:Coleta autônoma e em tempo real dos dados dos alunos para garantia de presença e emissão imediata de certificados.

## 😫 2. O Problema Real (A Dor)

Qual é a dor do mundo real que estamos resolvendo?
R:Em eventos e palestras lotadas, a lista de presença física (papel) gera filas, possui caligrafia ilegível e muitas vezes não circula por toda a sala. Como resultado, o palestrante perde o contato com a plateia e os alunos ficam sem seus certificados de horas complementares.

## 👥 3. Público-Alvo (As Personas)

O sistema é desenhado para atender às necessidades específicas destes dois perfis:
João (O Aluno): Quer registrar sua presença de forma ultra-rápida (em menos de 15 segundos) usando seu próprio celular, sem precisar sair de sua cadeira.
Ana (A Gestora/Organizadora): Quer acessar o sistema após o evento e exportar uma lista limpa em CSV com todos os dados validados para processar os certificados.

## 🔍 4. Checklist de Descoberta (5 Questões)

Critérios fundamentais que a IA deve respeitar ao propor soluções:
Fonte do Dado: O próprio celular do aluno via navegador (web).
Entrega: Persistência imediata em banco de dados local e visibilidade para o gestor.
Regra de Ouro: O sistema não deve depender de um humano passando papel na sala.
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
Foco: Um formulário web simples com apenas 3 campos (Nome, Email, Matrícula) e um checkbox de LGPD entrega todo o valor necessário para o MVP.

### 🛂 Instrução para a IA

"Antes de iniciar a Fase 2 (Requisitos), leia este arquivo. Qualquer funcionalidade sugerida que fira os limites do Item 5 ou o Mindset do Item 6 deve ser descartada imediatamente".
