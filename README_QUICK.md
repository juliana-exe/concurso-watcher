# 🎯 Concurso Watcher - Desktop App

> Monitora automaticamente atualizações em processos seletivos e concursos públicos com notificações do Windows!

## ⚡ Início Rápido

### 1. Instalar
```cmd
iniciar.bat
```

OU

```powershell
pip install -r requirements_desktop.txt
python concurso_watcher_app.py
```

### 2. Configurar (primeira vez)

1. **Adicionar Termos** → Aba "Termos de Busca"
   - Exemplo: "João da Silva", "IFSP", "Polícia Federal"

2. **Adicionar Fontes** → Aba "Fontes (URLs)"
   - Exemplo: `https://www.pciconcursos.com.br/rss/concursos/` (RSS)

3. **Ativar Notificações** → Aba "Configurações"
   - ☑ Ativar notificações do Windows
   - Botão "Testar Notificação"

4. **Agendar Execução Automática** → Aba "Configurações"
   - Botão "Criar Tarefa no Task Scheduler"
   - Pronto! Inicia com o Windows automaticamente

### 3. Iniciar Monitoramento

- **Aba "Monitoramento"**
- Configure intervalo (ex: 30 min)
- Clique "Iniciar Monitoramento"
- Minimize e deixe rodando!

## 🔔 Funcionalidades

✅ **Interface gráfica completa** (Tkinter)  
✅ **Notificações do Windows** - Avisa quando encontra novidades  
✅ **Agendamento automático** - Task Scheduler (inicia com Windows)  
✅ **Suporte RSS e HTML** - Busca em feeds e páginas web  
✅ **Seletores CSS** - Busca precisa em páginas HTML  
✅ **Histórico completo** - SQLite database  
✅ **Ativar/desativar fontes** - Controle total  
✅ **Verificação manual** - Botão "Verificar Agora"  

## 📋 Abas da Aplicação

| Aba | Função |
|-----|--------|
| **Monitoramento** | Iniciar/parar, verificar agora, ver últimos resultados |
| **Termos de Busca** | Adicionar/remover termos (nomes, palavras-chave) |
| **Fontes (URLs)** | Gerenciar URLs de RSS e HTML |
| **Histórico** | Todos os itens encontrados (duplo clique = abrir link) |
| **Configurações** | Notificações, Task Scheduler, informações |

## 🎯 Fluxo de Uso

```
Setup (uma vez):
1. Adicionar termos
2. Adicionar fontes  
3. Ativar notificações
4. Criar tarefa agendada

Uso (automático):
- Windows inicia
- App inicia automaticamente
- Monitora em background
- Notifica quando encontra novidades ✨
```

## 📚 Documentação

- **GUIA_COMPLETO.md** - Guia detalhado com tudo
- **README_DESKTOP.md** - Documentação técnica original

## 🔧 Gerenciar Task Scheduler

### Via Aplicação (Recomendado)
- Aba "Configurações"
- Botões: Criar / Remover / Verificar Status

### Via Windows
1. Pressione `Win + R`
2. Digite: `taskschd.msc`
3. Procure: "ConcursoWatcher"

### Via CMD
```cmd
# Ver status
schtasks /query /tn "ConcursoWatcher"

# Executar agora
schtasks /run /tn "ConcursoWatcher"

# Remover
schtasks /delete /tn "ConcursoWatcher" /f
```

## 💡 Dicas

- **Intervalos**: 30-60 min é ideal
- **Fontes**: Teste com poucas primeiro
- **Notificações**: Teste antes de usar (aba Configurações)
- **Histórico**: Duplo clique abre o link no navegador
- **Minimizar**: Pode minimizar, continua rodando

## ❓ Problemas Comuns

### Erro ao criar tarefa no Task Scheduler
→ Execute como administrador (botão direito → "Executar como administrador")

### Notificações não aparecem
→ Configurações do Windows → Sistema → Notificações → Permitir Python

### Aplicação não inicia sozinha
→ Verificar se tarefa foi criada (aba Configurações → Verificar Status)

## 📁 Arquivos

```
concurso-watcher/
├── concurso_watcher_app.py      # ← Aplicação principal
├── requirements_desktop.txt      # Dependências
├── iniciar.bat                   # Script de início rápido
├── README_QUICK.md              # Este arquivo
├── GUIA_COMPLETO.md             # Guia detalhado
└── concurso_watcher.db          # Database (criado automaticamente)
```

## 🚀 Exemplos de Fontes

### RSS (mais confiável)
```
PCI Concursos: https://www.pciconcursos.com.br/rss/concursos/
```

### HTML (requer seletor CSS)
```
Nome: Concursos Brasil
URL: https://www.concursosnobrasil.com.br/
Tipo: html
Seletor: .concurso-item
```

**Dica**: Use F12 no navegador para encontrar seletores CSS

---

## ✨ Pronto para usar!

**Com notificações e agendamento = Zero esforço! 🎉**

Para mais detalhes, consulte **GUIA_COMPLETO.md**
