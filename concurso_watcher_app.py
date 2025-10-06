"""
Concurso Watcher - Aplicação Desktop
Monitora atualizações em URLs de processos seletivos e concursos públicos
"""
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import sqlite3
import requests
import feedparser
from bs4 import BeautifulSoup
import threading
import time
from datetime import datetime
import json
from pathlib import Path
import sys
import os
from win10toast import ToastNotifier
import subprocess

# Configurações
DB_PATH = 'concurso_watcher.db'
CONFIG_FILE = 'config.json'

# Notificador do Windows
toaster = ToastNotifier()


class ConcursoWatcherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Concurso Watcher")
        self.root.geometry("900x700")
        
        # Variáveis de controle
        self.monitoring_active = False
        self.monitor_thread = None
        self.check_interval = tk.IntVar(value=30)  # minutos
        self.enable_notifications = tk.BooleanVar(value=True)
        self.minimize_to_tray = tk.BooleanVar(value=False)
        
        # Inicializar banco de dados
        self.init_db()
        
        # Criar interface
        self.create_ui()
        
        # Carregar dados iniciais
        self.load_watches()
        self.load_sources()
        self.load_items()
        
    def init_db(self):
        """Inicializa o banco de dados SQLite"""
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        
        # Tabela de termos monitorados
        cur.execute('''
        CREATE TABLE IF NOT EXISTS watches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            term TEXT UNIQUE NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Tabela de fontes (URLs)
        cur.execute('''
        CREATE TABLE IF NOT EXISTS sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            url TEXT UNIQUE NOT NULL,
            type TEXT NOT NULL,
            selector TEXT,
            enabled INTEGER DEFAULT 1,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # Tabela de itens encontrados
        cur.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            watch_term TEXT NOT NULL,
            title TEXT,
            link TEXT,
            source TEXT,
            found_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        conn.commit()
        conn.close()
        
    def create_ui(self):
        """Cria a interface gráfica"""
        # Notebook (abas)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Aba 1: Monitoramento
        self.tab_monitor = ttk.Frame(notebook)
        notebook.add(self.tab_monitor, text='Monitoramento')
        self.create_monitor_tab()
        
        # Aba 2: Termos
        self.tab_terms = ttk.Frame(notebook)
        notebook.add(self.tab_terms, text='Termos de Busca')
        self.create_terms_tab()
        
        # Aba 3: Fontes (URLs)
        self.tab_sources = ttk.Frame(notebook)
        notebook.add(self.tab_sources, text='Fontes (URLs)')
        self.create_sources_tab()
        
        # Aba 4: Histórico
        self.tab_history = ttk.Frame(notebook)
        notebook.add(self.tab_history, text='Histórico')
        self.create_history_tab()
        
        # Aba 5: Configurações
        self.tab_config = ttk.Frame(notebook)
        notebook.add(self.tab_config, text='Configurações')
        self.create_config_tab()
        
    def create_monitor_tab(self):
        """Cria aba de monitoramento"""
        # Frame superior - controles
        control_frame = ttk.LabelFrame(self.tab_monitor, text="Controle", padding=10)
        control_frame.pack(fill='x', padx=5, pady=5)
        
        # Intervalo de verificação
        ttk.Label(control_frame, text="Verificar a cada:").grid(row=0, column=0, sticky='w', padx=5)
        interval_spin = ttk.Spinbox(control_frame, from_=5, to=120, textvariable=self.check_interval, width=10)
        interval_spin.grid(row=0, column=1, padx=5)
        ttk.Label(control_frame, text="minutos").grid(row=0, column=2, sticky='w')
        
        # Botões
        self.btn_start = ttk.Button(control_frame, text="Iniciar Monitoramento", command=self.start_monitoring)
        self.btn_start.grid(row=0, column=3, padx=10)
        
        self.btn_stop = ttk.Button(control_frame, text="Parar", command=self.stop_monitoring, state='disabled')
        self.btn_stop.grid(row=0, column=4, padx=5)
        
        self.btn_check_now = ttk.Button(control_frame, text="Verificar Agora", command=self.check_now)
        self.btn_check_now.grid(row=0, column=5, padx=5)
        
        # Frame de status
        status_frame = ttk.LabelFrame(self.tab_monitor, text="Status", padding=10)
        status_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.status_text = scrolledtext.ScrolledText(status_frame, height=20, wrap=tk.WORD)
        self.status_text.pack(fill='both', expand=True)
        
        # Frame de resultados
        results_frame = ttk.LabelFrame(self.tab_monitor, text="Últimos Resultados", padding=10)
        results_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.results_tree = ttk.Treeview(results_frame, columns=('Termo', 'Título', 'Fonte'), show='headings', height=8)
        self.results_tree.heading('Termo', text='Termo')
        self.results_tree.heading('Título', text='Título')
        self.results_tree.heading('Fonte', text='Fonte')
        self.results_tree.column('Termo', width=150)
        self.results_tree.column('Título', width=400)
        self.results_tree.column('Fonte', width=250)
        
        scrollbar = ttk.Scrollbar(results_frame, orient='vertical', command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def create_terms_tab(self):
        """Cria aba de termos de busca"""
        # Frame de adição
        add_frame = ttk.LabelFrame(self.tab_terms, text="Adicionar Termo", padding=10)
        add_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(add_frame, text="Termo:").grid(row=0, column=0, sticky='w', padx=5)
        self.term_entry = ttk.Entry(add_frame, width=50)
        self.term_entry.grid(row=0, column=1, padx=5)
        
        ttk.Button(add_frame, text="Adicionar", command=self.add_term).grid(row=0, column=2, padx=5)
        
        # Frame de lista
        list_frame = ttk.LabelFrame(self.tab_terms, text="Termos Monitorados", padding=10)
        list_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.terms_tree = ttk.Treeview(list_frame, columns=('ID', 'Termo', 'Data'), show='headings', height=20)
        self.terms_tree.heading('ID', text='ID')
        self.terms_tree.heading('Termo', text='Termo')
        self.terms_tree.heading('Data', text='Data de Criação')
        self.terms_tree.column('ID', width=50)
        self.terms_tree.column('Termo', width=400)
        self.terms_tree.column('Data', width=200)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.terms_tree.yview)
        self.terms_tree.configure(yscrollcommand=scrollbar.set)
        
        self.terms_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botão remover
        ttk.Button(list_frame, text="Remover Selecionado", command=self.remove_term).pack(pady=5)
        
    def create_sources_tab(self):
        """Cria aba de fontes (URLs)"""
        # Frame de adição
        add_frame = ttk.LabelFrame(self.tab_sources, text="Adicionar Fonte", padding=10)
        add_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(add_frame, text="Nome:").grid(row=0, column=0, sticky='w', padx=5)
        self.source_name_entry = ttk.Entry(add_frame, width=30)
        self.source_name_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(add_frame, text="URL:").grid(row=1, column=0, sticky='w', padx=5)
        self.source_url_entry = ttk.Entry(add_frame, width=60)
        self.source_url_entry.grid(row=1, column=1, columnspan=3, padx=5, pady=5)
        
        ttk.Label(add_frame, text="Tipo:").grid(row=2, column=0, sticky='w', padx=5)
        self.source_type = ttk.Combobox(add_frame, values=['html', 'rss'], state='readonly', width=10)
        self.source_type.set('html')
        self.source_type.grid(row=2, column=1, sticky='w', padx=5)
        
        ttk.Label(add_frame, text="Seletor CSS (opcional):").grid(row=2, column=2, sticky='w', padx=5)
        self.source_selector_entry = ttk.Entry(add_frame, width=30)
        self.source_selector_entry.grid(row=2, column=3, padx=5)
        
        ttk.Button(add_frame, text="Adicionar Fonte", command=self.add_source).grid(row=3, column=1, pady=10)
        
        # Frame de lista
        list_frame = ttk.LabelFrame(self.tab_sources, text="Fontes Cadastradas", padding=10)
        list_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.sources_tree = ttk.Treeview(list_frame, columns=('ID', 'Nome', 'URL', 'Tipo', 'Ativa'), show='headings', height=15)
        self.sources_tree.heading('ID', text='ID')
        self.sources_tree.heading('Nome', text='Nome')
        self.sources_tree.heading('URL', text='URL')
        self.sources_tree.heading('Tipo', text='Tipo')
        self.sources_tree.heading('Ativa', text='Ativa')
        self.sources_tree.column('ID', width=50)
        self.sources_tree.column('Nome', width=150)
        self.sources_tree.column('URL', width=400)
        self.sources_tree.column('Tipo', width=80)
        self.sources_tree.column('Ativa', width=80)
        
        scrollbar = ttk.Scrollbar(list_frame, orient='vertical', command=self.sources_tree.yview)
        self.sources_tree.configure(yscrollcommand=scrollbar.set)
        
        self.sources_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Botões
        btn_frame = ttk.Frame(list_frame)
        btn_frame.pack(pady=5)
        ttk.Button(btn_frame, text="Ativar/Desativar", command=self.toggle_source).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Remover Selecionado", command=self.remove_source).pack(side='left', padx=5)
        
    def create_history_tab(self):
        """Cria aba de histórico"""
        control_frame = ttk.Frame(self.tab_history)
        control_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Button(control_frame, text="Atualizar", command=self.load_items).pack(side='left', padx=5)
        ttk.Button(control_frame, text="Limpar Histórico", command=self.clear_history).pack(side='left', padx=5)
        
        # Árvore de histórico
        tree_frame = ttk.Frame(self.tab_history)
        tree_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        self.history_tree = ttk.Treeview(tree_frame, columns=('ID', 'Termo', 'Título', 'Link', 'Fonte', 'Data'), show='headings', height=25)
        self.history_tree.heading('ID', text='ID')
        self.history_tree.heading('Termo', text='Termo')
        self.history_tree.heading('Título', text='Título')
        self.history_tree.heading('Link', text='Link')
        self.history_tree.heading('Fonte', text='Fonte')
        self.history_tree.heading('Data', text='Encontrado em')
        self.history_tree.column('ID', width=50)
        self.history_tree.column('Termo', width=120)
        self.history_tree.column('Título', width=300)
        self.history_tree.column('Link', width=250)
        self.history_tree.column('Fonte', width=200)
        self.history_tree.column('Data', width=150)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind duplo clique para abrir link
        self.history_tree.bind('<Double-1>', self.open_link)
        
    def create_config_tab(self):
        """Cria aba de configurações"""
        # Frame de notificações
        notif_frame = ttk.LabelFrame(self.tab_config, text="Notificações", padding=10)
        notif_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Checkbutton(notif_frame, text="Ativar notificações do Windows", 
                       variable=self.enable_notifications).pack(anchor='w', pady=5)
        
        ttk.Button(notif_frame, text="Testar Notificação", 
                  command=self.test_notification).pack(pady=5)
        
        # Frame de agendamento
        schedule_frame = ttk.LabelFrame(self.tab_config, text="Agendamento (Task Scheduler)", padding=10)
        schedule_frame.pack(fill='x', padx=5, pady=5)
        
        ttk.Label(schedule_frame, text="Configure a execução automática no Windows:").pack(anchor='w', pady=5)
        
        ttk.Button(schedule_frame, text="Criar Tarefa no Task Scheduler", 
                  command=self.create_scheduled_task).pack(pady=5)
        
        ttk.Button(schedule_frame, text="Remover Tarefa do Task Scheduler", 
                  command=self.remove_scheduled_task).pack(pady=5)
        
        ttk.Button(schedule_frame, text="Verificar Status da Tarefa", 
                  command=self.check_scheduled_task).pack(pady=5)
        
        # Frame de informações
        info_frame = ttk.LabelFrame(self.tab_config, text="Informações", padding=10)
        info_frame.pack(fill='both', expand=True, padx=5, pady=5)
        
        info_text = scrolledtext.ScrolledText(info_frame, height=15, wrap=tk.WORD)
        info_text.pack(fill='both', expand=True)
        
        info = f"""INFORMAÇÕES DO SISTEMA

Caminho da aplicação: {os.path.abspath(__file__)}
Banco de dados: {os.path.abspath(DB_PATH)}
Python: {sys.version}

TASK SCHEDULER
- A tarefa será criada com o nome "ConcursoWatcher"
- Executará automaticamente ao iniciar o Windows
- Inicia minimizado em segundo plano
- Verificações periódicas conforme configurado

NOTIFICAÇÕES
- Notificações aparecem no canto inferior direito do Windows
- Mostram quantos novos itens foram encontrados
- Clique na notificação para abrir a aplicação
"""
        info_text.insert('1.0', info)
        info_text.config(state='disabled')
        
    # Métodos de gerenciamento de termos
    def add_term(self):
        """Adiciona um novo termo de busca"""
        term = self.term_entry.get().strip()
        if not term:
            messagebox.showwarning("Aviso", "Digite um termo para adicionar")
            return
            
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        try:
            cur.execute('INSERT INTO watches (term) VALUES (?)', (term,))
            conn.commit()
            self.term_entry.delete(0, tk.END)
            self.load_watches()
            self.log_status(f"✓ Termo adicionado: {term}")
        except sqlite3.IntegrityError:
            messagebox.showwarning("Aviso", "Este termo já está cadastrado")
        finally:
            conn.close()
            
    def remove_term(self):
        """Remove termo selecionado"""
        selection = self.terms_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione um termo para remover")
            return
            
        item = self.terms_tree.item(selection[0])
        term_id = item['values'][0]
        
        if messagebox.askyesno("Confirmar", "Deseja remover este termo?"):
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute('DELETE FROM watches WHERE id = ?', (term_id,))
            conn.commit()
            conn.close()
            self.load_watches()
            self.log_status(f"✓ Termo removido")
            
    def load_watches(self):
        """Carrega termos na lista"""
        for item in self.terms_tree.get_children():
            self.terms_tree.delete(item)
            
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute('SELECT id, term, created_at FROM watches ORDER BY created_at DESC')
        for row in cur.fetchall():
            self.terms_tree.insert('', 'end', values=row)
        conn.close()
        
    # Métodos de gerenciamento de fontes
    def add_source(self):
        """Adiciona nova fonte (URL)"""
        name = self.source_name_entry.get().strip()
        url = self.source_url_entry.get().strip()
        source_type = self.source_type.get()
        selector = self.source_selector_entry.get().strip()
        
        if not url:
            messagebox.showwarning("Aviso", "Digite uma URL")
            return
            
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        try:
            cur.execute('INSERT INTO sources (name, url, type, selector) VALUES (?, ?, ?, ?)',
                       (name, url, source_type, selector))
            conn.commit()
            self.source_name_entry.delete(0, tk.END)
            self.source_url_entry.delete(0, tk.END)
            self.source_selector_entry.delete(0, tk.END)
            self.load_sources()
            self.log_status(f"✓ Fonte adicionada: {name or url}")
        except sqlite3.IntegrityError:
            messagebox.showwarning("Aviso", "Esta URL já está cadastrada")
        finally:
            conn.close()
            
    def remove_source(self):
        """Remove fonte selecionada"""
        selection = self.sources_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione uma fonte para remover")
            return
            
        item = self.sources_tree.item(selection[0])
        source_id = item['values'][0]
        
        if messagebox.askyesno("Confirmar", "Deseja remover esta fonte?"):
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute('DELETE FROM sources WHERE id = ?', (source_id,))
            conn.commit()
            conn.close()
            self.load_sources()
            self.log_status(f"✓ Fonte removida")
            
    def toggle_source(self):
        """Ativa/desativa fonte selecionada"""
        selection = self.sources_tree.selection()
        if not selection:
            messagebox.showwarning("Aviso", "Selecione uma fonte")
            return
            
        item = self.sources_tree.item(selection[0])
        source_id = item['values'][0]
        
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute('SELECT enabled FROM sources WHERE id = ?', (source_id,))
        current = cur.fetchone()[0]
        new_status = 0 if current == 1 else 1
        cur.execute('UPDATE sources SET enabled = ? WHERE id = ?', (new_status, source_id))
        conn.commit()
        conn.close()
        self.load_sources()
        status = "ativada" if new_status == 1 else "desativada"
        self.log_status(f"✓ Fonte {status}")
        
    def load_sources(self):
        """Carrega fontes na lista"""
        for item in self.sources_tree.get_children():
            self.sources_tree.delete(item)
            
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute('SELECT id, name, url, type, enabled FROM sources ORDER BY created_at DESC')
        for row in cur.fetchall():
            enabled_text = "Sim" if row[4] == 1 else "Não"
            self.sources_tree.insert('', 'end', values=(row[0], row[1], row[2], row[3], enabled_text))
        conn.close()
        
    # Métodos de monitoramento
    def start_monitoring(self):
        """Inicia monitoramento automático"""
        self.monitoring_active = True
        self.btn_start.config(state='disabled')
        self.btn_stop.config(state='normal')
        self.log_status(f"▶ Monitoramento iniciado (intervalo: {self.check_interval.get()} min)")
        
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()
        
    def stop_monitoring(self):
        """Para monitoramento automático"""
        self.monitoring_active = False
        self.btn_start.config(state='normal')
        self.btn_stop.config(state='disabled')
        self.log_status("⏸ Monitoramento pausado")
        
    def monitor_loop(self):
        """Loop de monitoramento"""
        while self.monitoring_active:
            self.perform_check()
            # Aguarda o intervalo em pequenos passos para permitir parada rápida
            for _ in range(self.check_interval.get() * 60):
                if not self.monitoring_active:
                    break
                time.sleep(1)
                
    def check_now(self):
        """Executa verificação imediata"""
        self.log_status("🔍 Iniciando verificação manual...")
        threading.Thread(target=self.perform_check, daemon=True).start()
        
    def perform_check(self):
        """Executa a verificação de atualizações"""
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            
            # Buscar termos e fontes
            cur.execute('SELECT term FROM watches')
            terms = [row[0] for row in cur.fetchall()]
            
            cur.execute('SELECT name, url, type, selector FROM sources WHERE enabled = 1')
            sources = cur.fetchall()
            
            if not terms:
                self.log_status("⚠ Nenhum termo cadastrado")
                conn.close()
                return
                
            if not sources:
                self.log_status("⚠ Nenhuma fonte ativa")
                conn.close()
                return
                
            new_items = []
            
            for term in terms:
                for source in sources:
                    name, url, source_type, selector = source
                    
                    try:
                        if source_type == 'rss':
                            results = self.search_rss(url, term)
                        else:
                            results = self.search_html(url, term, selector)
                            
                        for result in results:
                            # Verificar se já existe
                            cur.execute('SELECT id FROM items WHERE link = ? AND watch_term = ?',
                                      (result['link'], term))
                            if not cur.fetchone():
                                cur.execute('''INSERT INTO items (watch_term, title, link, source)
                                             VALUES (?, ?, ?, ?)''',
                                          (term, result['title'], result['link'], url))
                                new_items.append({
                                    'term': term,
                                    'title': result['title'],
                                    'source': name or url
                                })
                                
                    except Exception as e:
                        self.log_status(f"✗ Erro em {url}: {str(e)}")
                        
            conn.commit()
            conn.close()
            
            # Atualizar interface
            if new_items:
                self.log_status(f"✓ {len(new_items)} novo(s) item(ns) encontrado(s)!")
                
                # Mostrar notificação do Windows
                if self.enable_notifications.get():
                    self.show_notification(
                        f"Concurso Watcher - {len(new_items)} novidade(s)!",
                        f"Encontrado(s) {len(new_items)} novo(s) item(ns)"
                    )
                
                for item in new_items:
                    self.results_tree.insert('', 0, values=(item['term'], item['title'], item['source']))
                self.load_items()
            else:
                self.log_status(f"✓ Verificação concluída às {datetime.now().strftime('%H:%M:%S')} - Nenhuma novidade")
                
        except Exception as e:
            self.log_status(f"✗ Erro na verificação: {str(e)}")
            
    def search_rss(self, url, term):
        """Busca em feed RSS"""
        results = []
        feed = feedparser.parse(url)
        
        for entry in feed.entries:
            title = entry.get('title', '')
            link = entry.get('link', '')
            summary = entry.get('summary', '')
            text = (title + ' ' + summary).lower()
            
            if term.lower() in text:
                results.append({'title': title, 'link': link})
                
        return results
        
    def search_html(self, url, term, selector=None):
        """Busca em página HTML"""
        results = []
        
        try:
            r = requests.get(url, timeout=10, headers={'User-Agent': 'Mozilla/5.0'})
            r.raise_for_status()
            soup = BeautifulSoup(r.text, 'html.parser')
            
            if selector:
                # Usar seletor específico
                nodes = soup.select(selector)
                for node in nodes:
                    text = node.get_text(separator=' ')
                    if term.lower() in text.lower():
                        a = node.find('a')
                        link = a.get('href') if a else url
                        if link and not link.startswith('http'):
                            from urllib.parse import urljoin
                            link = urljoin(url, link)
                        title = text.strip()[:200]
                        results.append({'title': title, 'link': link})
            else:
                # Busca genérica
                text = soup.get_text(separator=' ')
                if term.lower() in text.lower():
                    results.append({'title': f'Menção encontrada em {url}', 'link': url})
                    
        except Exception as e:
            raise e
            
        return results
        
    def load_items(self):
        """Carrega histórico de itens"""
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
            
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute('''SELECT id, watch_term, title, link, source, found_at 
                      FROM items ORDER BY found_at DESC LIMIT 1000''')
        for row in cur.fetchall():
            self.history_tree.insert('', 'end', values=row)
        conn.close()
        
    def clear_history(self):
        """Limpa histórico"""
        if messagebox.askyesno("Confirmar", "Deseja limpar todo o histórico?"):
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute('DELETE FROM items')
            conn.commit()
            conn.close()
            self.load_items()
            for item in self.results_tree.get_children():
                self.results_tree.delete(item)
            self.log_status("✓ Histórico limpo")
            
    def open_link(self, event):
        """Abre link no navegador"""
        selection = self.history_tree.selection()
        if selection:
            item = self.history_tree.item(selection[0])
            link = item['values'][3]
            import webbrowser
            webbrowser.open(link)
            
    def log_status(self, message):
        """Adiciona mensagem ao log de status"""
        timestamp = datetime.now().strftime('%H:%M:%S')
        self.status_text.insert('1.0', f"[{timestamp}] {message}\n")
        self.status_text.see('1.0')
        
    def show_notification(self, title, message):
        """Mostra notificação do Windows"""
        try:
            # Executar em thread separada para não bloquear
            threading.Thread(target=lambda: toaster.show_toast(
                title,
                message,
                duration=10,
                icon_path=None,
                threaded=True
            ), daemon=True).start()
        except Exception as e:
            self.log_status(f"⚠ Erro ao mostrar notificação: {str(e)}")
            
    def test_notification(self):
        """Testa notificação do Windows"""
        self.show_notification(
            "Concurso Watcher - Teste",
            "Se você está vendo isso, as notificações estão funcionando!"
        )
        self.log_status("✓ Notificação de teste enviada")
        
    def create_scheduled_task(self):
        """Cria tarefa no Task Scheduler do Windows"""
        try:
            script_path = os.path.abspath(__file__)
            python_exe = sys.executable
            
            # Comando XML para criar a tarefa
            task_xml = f"""<?xml version="1.0" encoding="UTF-16"?>
<Task version="1.2" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>Monitora atualizações em processos seletivos e concursos públicos</Description>
  </RegistrationInfo>
  <Triggers>
    <LogonTrigger>
      <Enabled>true</Enabled>
    </LogonTrigger>
  </Triggers>
  <Principals>
    <Principal>
      <LogonType>InteractiveToken</LogonType>
      <RunLevel>LeastPrivilege</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <AllowHardTerminate>true</AllowHardTerminate>
    <StartWhenAvailable>true</StartWhenAvailable>
    <RunOnlyIfNetworkAvailable>false</RunOnlyIfNetworkAvailable>
    <AllowStartOnDemand>true</AllowStartOnDemand>
    <Enabled>true</Enabled>
    <Hidden>false</Hidden>
    <RunOnlyIfIdle>false</RunOnlyIfIdle>
    <WakeToRun>false</WakeToRun>
    <ExecutionTimeLimit>PT0S</ExecutionTimeLimit>
    <Priority>7</Priority>
  </Settings>
  <Actions>
    <Exec>
      <Command>"{python_exe}"</Command>
      <Arguments>"{script_path}"</Arguments>
      <WorkingDirectory>{os.path.dirname(script_path)}</WorkingDirectory>
    </Exec>
  </Actions>
</Task>"""
            
            # Salvar XML temporário
            xml_path = os.path.join(os.path.dirname(script_path), 'task_temp.xml')
            with open(xml_path, 'w', encoding='utf-16') as f:
                f.write(task_xml)
            
            # Criar tarefa usando schtasks
            cmd = f'schtasks /create /tn "ConcursoWatcher" /xml "{xml_path}" /f'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            # Remover XML temporário
            try:
                os.remove(xml_path)
            except:
                pass
            
            if result.returncode == 0:
                messagebox.showinfo(
                    "Sucesso",
                    "Tarefa criada com sucesso!\n\n"
                    "A aplicação será executada automaticamente:\n"
                    "- Ao iniciar o Windows\n"
                    "- Minimizada em segundo plano\n\n"
                    "Para desativar, use 'Remover Tarefa do Task Scheduler'"
                )
                self.log_status("✓ Tarefa criada no Task Scheduler")
            else:
                messagebox.showerror(
                    "Erro",
                    f"Erro ao criar tarefa:\n{result.stderr}\n\n"
                    "Execute a aplicação como administrador."
                )
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar tarefa: {str(e)}")
            
    def remove_scheduled_task(self):
        """Remove tarefa do Task Scheduler"""
        try:
            if messagebox.askyesno("Confirmar", "Deseja remover a tarefa do Task Scheduler?"):
                cmd = 'schtasks /delete /tn "ConcursoWatcher" /f'
                result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                
                if result.returncode == 0:
                    messagebox.showinfo("Sucesso", "Tarefa removida com sucesso!")
                    self.log_status("✓ Tarefa removida do Task Scheduler")
                else:
                    messagebox.showwarning("Aviso", "Tarefa não encontrada ou já foi removida.")
                    
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao remover tarefa: {str(e)}")
            
    def check_scheduled_task(self):
        """Verifica status da tarefa no Task Scheduler"""
        try:
            cmd = 'schtasks /query /tn "ConcursoWatcher" /fo LIST /v'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Extrair informações relevantes
                lines = result.stdout.split('\n')
                info = []
                for line in lines:
                    if any(key in line for key in ['TaskName', 'Status', 'Next Run Time', 'Last Run Time']):
                        info.append(line.strip())
                
                status_text = '\n'.join(info) if info else result.stdout
                messagebox.showinfo("Status da Tarefa", status_text)
            else:
                messagebox.showinfo("Info", "Tarefa 'ConcursoWatcher' não encontrada no Task Scheduler.")
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao verificar tarefa: {str(e)}")


def main():
    root = tk.Tk()
    app = ConcursoWatcherApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
