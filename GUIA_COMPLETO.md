# Guia Completo - Concurso Watcher

## 🎯 Novos Recursos Adicionados

### ✅ Notificações do Windows
- Notificações nativas do Windows 10/11
- Aparecem no canto inferior direito
- Mostram quantos novos itens foram encontrados
- Configurável (pode ser ativado/desativado)

### ✅ Agendamento via Task Scheduler
- Inicia automaticamente com o Windows
- Executa em segundo plano
- Não precisa lembrar de abrir o programa
- Fácil de ativar/desativar

---

## 🚀 Início Rápido

### Opção 1: Usando o script automático
```cmd
iniciar.bat
```

### Opção 2: Manual
```powershell
pip install -r requirements_desktop.txt
python concurso_watcher_app.py
```

---

## 📋 Como Configurar Tudo

### 1️⃣ Primeira Execução

1. Execute a aplicação
2. Vá para aba **"Configurações"**
3. Marque **"Ativar notificações do Windows"**
4. Clique em **"Testar Notificação"** para verificar

### 2️⃣ Adicionar Termos e Fontes

**Termos de Busca** (aba 2):
- Digite o termo: `João da Silva`
- Clique em "Adicionar"
- Repita para quantos termos quiser

**Fontes** (aba 3):
- Nome: `PCI Concursos`
- URL: `https://www.pciconcursos.com.br/rss/concursos/`
- Tipo: `rss`
- Clique em "Adicionar Fonte"

### 3️⃣ Configurar Execução Automática

**Opção A: Via Task Scheduler (Recomendado)**

1. Vá para aba **"Configurações"**
2. Clique em **"Criar Tarefa no Task Scheduler"**
3. Aguarde confirmação
4. Pronto! A aplicação iniciará automaticamente ao ligar o PC

**Importante**: 
- Pode solicitar permissão de administrador
- Se der erro, execute a aplicação como administrador (botão direito → Executar como administrador)

**Opção B: Atalho na Inicialização**

1. Pressione `Win + R`
2. Digite: `shell:startup`
3. Crie um atalho de `concurso_watcher_app.py` nesta pasta

### 4️⃣ Iniciar Monitoramento

1. Vá para aba **"Monitoramento"**
2. Configure o intervalo (ex: 30 minutos)
3. Clique em **"Iniciar Monitoramento"**
4. Minimize a janela e deixe rodando!

---

## 🔔 Sobre as Notificações

### Como Funcionam
- Aparecem apenas quando **novos itens** são encontrados
- Não incomodam durante o trabalho
- Duração: 10 segundos
- Som discreto

### Exemplo de Notificação
```
Concurso Watcher - 3 novidade(s)!
Encontrado(s) 3 novo(s) item(ns)
```

### Testar Notificações
1. Aba "Configurações"
2. Botão "Testar Notificação"
3. Uma notificação de teste aparecerá

### Solução de Problemas
**Notificação não aparece?**
- Verifique se as notificações do Windows estão ativadas
- Vá em: Configurações → Sistema → Notificações
- Verifique se Python está permitido

---

## ⏰ Sobre o Agendamento (Task Scheduler)

### O Que Faz
- **Inicia automaticamente** ao ligar o Windows
- **Executa em segundo plano** (não abre janela)
- **Monitora continuamente** conforme configurado
- **Envia notificações** quando encontra novidades

### Comandos Disponíveis

#### Criar Tarefa
- Local: Aba "Configurações"
- Botão: "Criar Tarefa no Task Scheduler"
- Requer: Permissão de administrador (às vezes)

#### Verificar Status
- Botão: "Verificar Status da Tarefa"
- Mostra: Estado atual, última execução, próxima execução

#### Remover Tarefa
- Botão: "Remover Tarefa do Task Scheduler"
- Remove a execução automática

### Gerenciar Manualmente

Você também pode gerenciar pelo Windows:

1. Pressione `Win + R`
2. Digite: `taskschd.msc`
3. Procure por: `ConcursoWatcher`

---

## 📊 Fluxo de Uso Recomendado

### Setup Inicial (uma vez)
```
1. Executar aplicação
2. Adicionar termos de busca
3. Adicionar fontes (URLs)
4. Ativar notificações
5. Criar tarefa no Task Scheduler
```

### Uso Diário (automático)
```
1. Windows inicia
2. Aplicação inicia automaticamente
3. Monitora conforme configurado
4. Notifica quando encontra novidades
5. Você abre o app e confere o histórico
```

### Verificação Manual (opcional)
```
1. Abrir aplicação
2. Aba "Monitoramento"
3. Clicar em "Verificar Agora"
```

---

## 🎨 Dicas Avançadas

### Executar Minimizado
Se criou a tarefa no Task Scheduler, a aplicação já inicia minimizada.

Para minimizar manualmente:
- Minimize a janela normalmente
- O monitoramento continua em background

### Múltiplas Instâncias
- O Task Scheduler impede múltiplas instâncias
- Se tentar abrir duas vezes, a segunda não iniciará
- Isso evita duplicação de verificações

### Logs e Histórico
- Tudo fica registrado no banco de dados
- Aba "Histórico" mostra todos os itens encontrados
- Duplo clique em qualquer item abre o link

### Performance
- Intervalos recomendados: 30-60 minutos
- Muitas fontes = mais tempo de verificação
- Desative fontes que não usa

---

## 🔧 Comandos Úteis

### Ver tarefa no Task Scheduler (CMD)
```cmd
schtasks /query /tn "ConcursoWatcher" /fo LIST /v
```

### Executar tarefa manualmente (CMD)
```cmd
schtasks /run /tn "ConcursoWatcher"
```

### Parar tarefa (CMD)
```cmd
schtasks /end /tn "ConcursoWatcher"
```

### Deletar tarefa (CMD)
```cmd
schtasks /delete /tn "ConcursoWatcher" /f
```

---

## ❓ Perguntas Frequentes

### A aplicação usa muita memória?
Não. Média de 50-100 MB em execução.

### Funciona sem internet?
Não. Precisa de internet para verificar as URLs.

### Posso adicionar quantas fontes quiser?
Sim, mas muitas fontes aumentam o tempo de verificação.

### As notificações incomodam?
Não. Aparecem apenas quando há novidades e duram 10s.

### Precisa deixar o PC ligado?
Sim, para o monitoramento automático funcionar.

### E se o PC hibernar/suspender?
Ao retornar, o monitoramento continua normalmente.

### Posso usar em múltiplos PCs?
Sim. Copie a pasta completa para outro PC e execute.

---

## 🛠️ Solução de Problemas

### Erro ao criar tarefa no Task Scheduler
**Solução**: Execute a aplicação como administrador
1. Botão direito no `concurso_watcher_app.py`
2. "Executar como administrador"
3. Tente criar a tarefa novamente

### Notificações não aparecem
**Soluções**:
1. Verificar se notificações do Windows estão ativadas
2. Configurações → Sistema → Notificações
3. Permitir Python mostrar notificações

### Aplicação não inicia automaticamente
**Verificar**:
1. Tarefa criada? (Aba Configurações → Verificar Status)
2. Tarefa ativada no Task Scheduler?
3. PC está desligando ou hibernando?

### Erro "Module not found"
**Solução**: Reinstalar dependências
```cmd
pip install -r requirements_desktop.txt
```

---

## 📞 Estrutura de Arquivos

```
concurso-watcher/
│
├── concurso_watcher_app.py    # Aplicação principal
├── requirements_desktop.txt    # Dependências
├── iniciar.bat                 # Script de inicialização
├── README_DESKTOP.md          # Documentação original
├── GUIA_COMPLETO.md           # Este guia
│
├── concurso_watcher.db        # Banco de dados (criado automaticamente)
└── config.json                # Configurações (criado automaticamente)
```

---

## ✨ Resumo

Com as notificações e agendamento configurados:

✅ **Sem esforço**: PC liga, app inicia, monitora
✅ **Sem preocupação**: Notificação avisa quando há novidades
✅ **Sem perder tempo**: Só abre quando realmente há algo novo
✅ **Total controle**: Liga/desliga quando quiser

---

**Pronto para usar! 🎉**

Qualquer dúvida, consulte este guia ou os logs na aba "Monitoramento".
