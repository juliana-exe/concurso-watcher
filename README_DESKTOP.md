# Concurso Watcher - Aplicação Desktop

Aplicação desktop em Python com interface Tkinter para monitorar atualizações em páginas de processos seletivos e editais de concursos públicos.

## Funcionalidades

- ✅ Interface gráfica intuitiva com Tkinter
- ✅ Gerenciamento de termos de busca (nomes, instituições, etc.)
- ✅ Gerenciamento de fontes (URLs) com suporte a RSS e HTML
- ✅ Seletores CSS personalizados para páginas HTML
- ✅ Monitoramento automático com intervalo configurável
- ✅ Verificação manual sob demanda
- ✅ Histórico completo de itens encontrados
- ✅ Ativação/desativação de fontes
- ✅ Persistência em SQLite
- ✅ Abertura de links com duplo clique

## Instalação

### Opção 1: Usando a extensão web (já criada)

A extensão web está na pasta raiz com backend Flask.

### Opção 2: Aplicação Desktop (este arquivo)

1. Instale as dependências:

```powershell
pip install -r requirements_desktop.txt
```

2. Execute a aplicação:

```powershell
python concurso_watcher_app.py
```

## Como Usar

### 1. Adicionar Termos de Busca

- Vá para a aba "Termos de Busca"
- Digite o termo (ex: "João da Silva", "IFSP", "Polícia Federal")
- Clique em "Adicionar"

### 2. Adicionar Fontes (URLs)

- Vá para a aba "Fontes (URLs)"
- Preencha:
  - **Nome**: Nome descritivo da fonte
  - **URL**: Endereço completo (https://...)
  - **Tipo**: Escolha RSS ou HTML
  - **Seletor CSS** (opcional): Para páginas HTML, use seletores como `.concursos`, `#editais`, etc.
- Clique em "Adicionar Fonte"

**Exemplos de fontes:**

```
Nome: PCI Concursos RSS
URL: https://www.pciconcursos.com.br/rss/concursos/
Tipo: rss

Nome: Concursos Brasil
URL: https://www.concursosnobrasil.com.br/
Tipo: html
Seletor: .concurso-item
```

### 3. Iniciar Monitoramento

- Vá para a aba "Monitoramento"
- Configure o intervalo de verificação (em minutos)
- Clique em "Iniciar Monitoramento"
- Ou use "Verificar Agora" para uma busca imediata

### 4. Ver Resultados

- **Aba Monitoramento**: Últimos resultados em tempo real
- **Aba Histórico**: Todos os itens encontrados
  - Duplo clique em um item para abrir o link no navegador

## Estrutura de Dados

### Banco de Dados (SQLite)

- `concurso_watcher.db` - Arquivo criado automaticamente
- Tabelas:
  - `watches` - Termos monitorados
  - `sources` - URLs das fontes
  - `items` - Histórico de itens encontrados

## Dicas de Uso

### Encontrar seletores CSS

1. Abra a página no navegador
2. Pressione F12 (DevTools)
3. Use a ferramenta de inspeção (ícone de seta)
4. Clique no elemento desejado
5. Copie o seletor CSS

**Exemplos comuns:**
- `.lista-concursos` - classe
- `#editais` - ID
- `article.concurso` - tag com classe
- `.content table tr` - elementos aninhados

### Fontes recomendadas

**RSS Feeds:**
- PCI Concursos: https://www.pciconcursos.com.br/rss/concursos/
- Folha Dirigida: https://www.folhadirigida.com.br/rss

**Páginas HTML:**
- Diários Oficiais estaduais
- Sites de instituições específicas (universidades, órgãos públicos)
- Portais de concursos

### Boas práticas

- Use intervalos de verificação razoáveis (30+ minutos) para não sobrecarregar os servidores
- Cadastre apenas fontes confiáveis
- Revise periodicamente as fontes desativadas
- Limpe o histórico antigo quando necessário

## Diferenças entre Extensão Web e Desktop

| Recurso | Extensão Web | Desktop |
|---------|-------------|---------|
| Interface | Popup do navegador | Janela completa |
| Background | Service Worker | Thread |
| Notificações | Chrome API | Sistema (futuro) |
| Portabilidade | Requer navegador | Aplicação standalone |
| Facilidade | Simples | Completa |

## Próximas Melhorias

- [ ] Notificações do sistema operacional
- [ ] Exportar histórico (CSV, Excel)
- [ ] Filtros avançados no histórico
- [ ] Estatísticas e gráficos
- [ ] Importar/exportar configurações
- [ ] Executar como serviço do Windows

## Solução de Problemas

**Erro de conexão:**
- Verifique sua conexão com internet
- Algumas URLs podem bloquear bots (tente mudar User-Agent)

**Nenhum resultado encontrado:**
- Verifique se o termo está escrito corretamente
- Teste o seletor CSS (pode ter mudado)
- Veja os logs na aba Monitoramento

**Aplicação lenta:**
- Reduza o número de fontes ativas
- Desative fontes que demoram muito
- Aumente o intervalo de verificação

## Licença

Livre para uso pessoal e educacional.
