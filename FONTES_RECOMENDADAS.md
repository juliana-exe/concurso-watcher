# Fontes Recomendadas para Concursos Públicos

## 🎯 Fontes RSS (Mais Confiáveis)

### Agregadores Gerais

**PCI Concursos**
- Nome: PCI Concursos - Todos
- URL: https://www.pciconcursos.com.br/rss/concursos/
- Tipo: RSS
- Observação: Atualizado frequentemente, muito completo

**Folha Dirigida**
- Nome: Folha Dirigida - Concursos
- URL: https://www.folhadirigida.com.br/rss
- Tipo: RSS

**JC Concursos**
- Nome: JC Concursos - Feed
- URL: https://www.jcconcursos.com.br/feed
- Tipo: RSS

### Por Região

**PCI Concursos - São Paulo**
- Nome: PCI SP
- URL: https://www.pciconcursos.com.br/rss/concursos/sp
- Tipo: RSS

**PCI Concursos - Rio de Janeiro**
- Nome: PCI RJ
- URL: https://www.pciconcursos.com.br/rss/concursos/rj
- Tipo: RSS

**PCI Concursos - Minas Gerais**
- Nome: PCI MG
- URL: https://www.pciconcursos.com.br/rss/concursos/mg
- Tipo: RSS

### Por Nível

**PCI - Nível Superior**
- URL: https://www.pciconcursos.com.br/rss/concursos/superior
- Tipo: RSS

**PCI - Nível Médio**
- URL: https://www.pciconcursos.com.br/rss/concursos/medio
- Tipo: RSS

## 🏛️ Órgãos Oficiais

### Federal

**Diário Oficial da União - Seção 3**
- Nome: DOU Seção 3
- URL: https://www.in.gov.br/rss/dou-s3.xml
- Tipo: RSS
- Observação: Avisos de concursos

**INEP (Educação)**
- Nome: INEP Notícias
- URL: https://www.gov.br/inep/pt-br/RSS
- Tipo: RSS

### Instituições de Ensino

**Institutos Federais - Exemplo IFSP**
- Nome: IFSP Concursos
- URL: https://www.ifsp.edu.br/
- Tipo: HTML
- Seletor: .concursos-item (verificar no site)

## 📋 Fontes HTML (Requerem Seletor CSS)

### Como Encontrar o Seletor:
1. Abra a página no navegador
2. Pressione F12 (DevTools)
3. Clique no ícone de inspeção (seta)
4. Clique no elemento desejado
5. Anote a classe ou ID

### Exemplos

**Concursos Brasil**
- URL: https://www.concursosnobrasil.com.br/concursos/
- Tipo: HTML
- Seletor: .concurso-listing (verificar)

**Gran Cursos (Notícias)**
- URL: https://www.grancursosonline.com.br/blog/
- Tipo: HTML  
- Seletor: article.post (verificar)

## 🎓 Universidades e Institutos

### Universidades Federais

**USP (exemplo)**
- Verificar seção de concursos no site
- Tipo: HTML
- Seletor: Varia por universidade

**UNICAMP**
- Similar, verificar estrutura

## 👮 Carreiras Policiais

**Concursos de Polícia**
- Use agregadores como PCI
- Filtre por termo: "Polícia Federal", "Polícia Civil", "PM"

## 💡 Dicas de Uso

### Termos Eficazes

Para encontrar resultados específicos, combine:

**Por Instituição:**
- IFSP
- USP
- Polícia Federal
- Receita Federal

**Por Cargo:**
- Professor
- Técnico Administrativo
- Analista
- Agente

**Por Nome (Processos Seletivos):**
- João da Silva
- Maria Santos

### Estratégia Recomendada

1. **Comece com RSS**: Mais confiável, menos erros
2. **Agregadores primeiro**: PCI, JC, Folha Dirigida
3. **Depois adicione específicos**: Órgãos que te interessam
4. **HTML apenas se necessário**: Para sites sem RSS

### Evitar

❌ Sites com muito JavaScript dinâmico  
❌ Sites que exigem login  
❌ PDFs (não funcionam bem)  
❌ Sites muito lentos

## 🔄 Manutenção

### Revisar Mensalmente

- Fontes ainda funcionam?
- URLs mudaram?
- Seletores CSS mudaram?

### Testar Novas Fontes

1. Adicione a fonte
2. Configure seletor (se HTML)
3. Clique "Verificar Agora"
4. Confira se encontrou resultados

## 📝 Template de Cadastro

Copie e cole no aplicativo:

```
=== RSS ===
Nome: [Nome descritivo]
URL: [URL completa do RSS]
Tipo: rss
Seletor: [deixar vazio]

=== HTML ===
Nome: [Nome descritivo]
URL: [URL da página]
Tipo: html
Seletor: [classe ou ID do elemento]
```

## 🎯 Configuração Rápida (Iniciantes)

Adicione estas 3 fontes para começar:

1. **PCI Concursos Geral**
   - URL: https://www.pciconcursos.com.br/rss/concursos/
   - Tipo: RSS

2. **PCI do seu estado** (exemplo SP)
   - URL: https://www.pciconcursos.com.br/rss/concursos/sp
   - Tipo: RSS

3. **JC Concursos**
   - URL: https://www.jcconcursos.com.br/feed
   - Tipo: RSS

**Termos para adicionar:**
- Seu nome completo (para processos seletivos)
- Instituições de interesse (IFSP, UFRJ, etc.)
- Carreiras (Professor, Analista, etc.)

---

**Lembre-se**: Qualidade > Quantidade

- 5-10 fontes bem escolhidas = Melhor que 50 aleatórias
- Teste antes de adicionar
- Desative fontes que não usam mais

---

**Arquivo criado em:** outubro/2025  
**Verificar periodicamente**: URLs e seletores podem mudar
