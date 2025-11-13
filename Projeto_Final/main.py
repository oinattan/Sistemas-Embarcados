import os
import sys
import threading
import subprocess
import time
import webbrowser
import shutil
from tkinter.scrolledtext import ScrolledText
import tkinter as tk
from tkinter import messagebox

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PROJECTS = [
    ("Projeto13 - Raspberry Pi", os.path.join(BASE_DIR, "Projeto13_RaspberryPi")),
    ("Projeto14 - PIC/Arduino", os.path.join(BASE_DIR, "Projeto14_Arduino")),
    ("Projeto15 - Técnicas de Depuração", os.path.join(BASE_DIR, "Projeto15_Testing")),
]


def open_path(path):
    try:
        if os.path.exists(path):
            os.startfile(path)
        else:
            messagebox.showerror("Erro", f"Caminho não existe: {path}")
    except Exception as e:
        messagebox.showerror("Erro", str(e))


def open_readme(proj_path):
    readme = os.path.join(proj_path, "README.md")
    if os.path.exists(readme):
        open_path(readme)
    else:
        messagebox.showinfo("Info", "README.md não encontrado nesta pasta")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Projeto_Final - Central de Projetos")
        self.geometry("700x320")
        self.flask_proc = None
        self.install_thread = None
        self.build_ui()

    def build_ui(self):
        header = tk.Label(self, text="Central de Projetos - Projetos 13, 14, 15", font=(None, 14, "bold"))
        header.pack(pady=8)

        frame = tk.Frame(self)
        frame.pack(fill=tk.BOTH, expand=True, padx=12, pady=6)

        for i, (name, path) in enumerate(PROJECTS):
            row = tk.Frame(frame)
            row.pack(fill=tk.X, pady=4)

            lbl = tk.Label(row, text=name, width=36, anchor="w")
            lbl.pack(side=tk.LEFT)

            btn_open = tk.Button(row, text="Abrir pasta", command=lambda p=path: open_path(p))
            btn_open.pack(side=tk.LEFT, padx=6)

            btn_readme = tk.Button(row, text="Abrir README", command=lambda p=path: open_readme(p))
            btn_readme.pack(side=tk.LEFT, padx=6)

            # Buttons specific to Projeto13 / Projeto14 quick actions
            if 'Projeto13_RaspberryPi' in path:
                btn_start = tk.Button(row, text="Start Flask", command=lambda p=path: self.start_flask(p))
                btn_start.pack(side=tk.LEFT, padx=6)
                btn_stop = tk.Button(row, text="Stop Flask", command=self.stop_flask)
                btn_stop.pack(side=tk.LEFT, padx=6)
                btn_web = tk.Button(row, text="Abrir Web", command=lambda: self.open_web_ui())
                btn_web.pack(side=tk.LEFT, padx=6)
            if 'Projeto14_Arduino' in path:
                btn_sketch = tk.Button(row, text="Abrir Sketch", command=lambda p=path: self.open_sketch(p))
                btn_sketch.pack(side=tk.LEFT, padx=6)
                btn_run_sim = tk.Button(row, text="Run Simulator", command=lambda p=path: self.run_simulator(p))
                btn_run_sim.pack(side=tk.LEFT, padx=6)
                btn_run_sim_key = tk.Button(row, text="Run Simulator (Key)", command=lambda p=path: self.run_simulator(p, mode='key'))
                btn_run_sim_key.pack(side=tk.LEFT, padx=6)
            if 'Projeto15_Testing' in path:
                btn_start_dev = tk.Button(row, text="Start Sim Device", command=lambda p=path: self.run_project15_device(p))
                btn_start_dev.pack(side=tk.LEFT, padx=6)
                btn_start_host = tk.Button(row, text="Start Host Tool", command=lambda p=path: self.run_project15_host(p))
                btn_start_host.pack(side=tk.LEFT, padx=6)
                btn_start_both = tk.Button(row, text="Start Device+Host", command=lambda p=path: self.run_project15_both(p))
                btn_start_both.pack(side=tk.LEFT, padx=6)

        bottom = tk.Frame(self)
        bottom.pack(pady=10)

        btn_open_root = tk.Button(bottom, text="Abrir pasta principal", command=lambda: open_path(BASE_DIR))
        btn_open_root.pack(side=tk.LEFT, padx=6)

        btn_install = tk.Button(bottom, text="Instalar requirements (raiz + subprojetos)", command=self.install_requirements)
        btn_install.pack(side=tk.LEFT, padx=6)

        btn_quit = tk.Button(bottom, text="Sair", command=self.quit)
        btn_quit.pack(side=tk.LEFT, padx=6)

        self.status_lbl = tk.Label(self, text="Status: ocioso")
        self.status_lbl.pack(side=tk.BOTTOM, fill=tk.X)

        # Área de logs do servidor Flask
        logs_label = tk.Label(self, text="Logs do servidor:")
        logs_label.pack(fill=tk.X, padx=12)
        self.log_widget = ScrolledText(self, height=10, state='disabled')
        self.log_widget.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0,12))

    def set_status(self, text):
        try:
            self.status_lbl.config(text=f"Status: {text}")
        except Exception:
            pass

    def install_requirements(self):
        if self.install_thread and self.install_thread.is_alive():
            messagebox.showinfo("Instalação", "Instalação já em andamento")
            return
        self.install_thread = threading.Thread(target=self._install_thread, daemon=True)
        self.install_thread.start()

    def _install_thread(self):
        self.set_status("instalando dependências...")
        # Tenta usar o mesmo python que está executando este script
        py_exec = sys.executable or shutil.which('python') or shutil.which('py')
        if not py_exec:
            messagebox.showerror("Erro", "Python não encontrado no sistema. Instale o Python e tente novamente.")
            self.set_status("erro: python não encontrado")
            return
        cmd = [py_exec, '-m', 'pip', 'install', '-r', 'requirements.txt']
        try:
            proc = subprocess.Popen(cmd, cwd=BASE_DIR, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
            # Ler saída para não travar
            for line in proc.stdout:
                pass
            proc.wait()
            if proc.returncode == 0:
                messagebox.showinfo("Instalação", "Dependências instaladas com sucesso")
                self.set_status("dependências instaladas")
            else:
                messagebox.showwarning("Instalação", f"Instalação terminou com código {proc.returncode}")
                self.set_status(f"erro no pip ({proc.returncode})")
        except Exception as e:
            messagebox.showerror("Erro", str(e))
            self.set_status("erro durante instalação")

    def _append_log(self, text):
        try:
            self.log_widget.configure(state='normal')
            self.log_widget.insert(tk.END, text)
            self.log_widget.see(tk.END)
            self.log_widget.configure(state='disabled')
        except Exception:
            pass

    def start_flask(self, proj_path=None):
        if self.flask_proc and self.flask_proc.poll() is None:
            messagebox.showinfo("Flask", "Servidor Flask já está rodando")
            return

        # proj_path pode ser o caminho para o app.py (passado pelo botão) ou uma pasta
        app_py = None
        if proj_path:
            # se foi passado um arquivo app.py
            if proj_path.endswith('app.py') and os.path.exists(proj_path):
                app_py = proj_path
                proj_path = os.path.dirname(app_py)
            else:
                app_py = os.path.join(proj_path, 'app.py')

        # se não existir, procurar automaticamente na base do projeto
        if not app_py or not os.path.exists(app_py):
            found = self.find_app_py(BASE_DIR)
            if found:
                app_py = found
                proj_path = os.path.dirname(app_py)

        if not app_py or not os.path.exists(app_py):
            messagebox.showerror("Erro", f"app.py não encontrado. Procure por 'app.py' nas pastas do projeto")
            return

        py_exec = sys.executable or shutil.which('python') or shutil.which('py')
        if not py_exec:
            messagebox.showerror("Erro", "Python não encontrado no sistema.")
            return

        try:
            # Inicia o servidor Flask em um processo separado (executando o arquivo app.py)
            self.flask_proc = subprocess.Popen(
                [py_exec, app_py],
                cwd=proj_path,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1
            )

            # inicia thread para ler saída e encaminhar para o widget de logs
            self._log_thread = threading.Thread(target=self._stream_flask_output, args=(self.flask_proc,), daemon=True)
            self._log_thread.start()

            # breve espera para checar se iniciou
            time.sleep(0.5)
            if self.flask_proc.poll() is None:
                self.set_status('Flask iniciado')
                messagebox.showinfo('Flask', 'Servidor Flask iniciado (http://localhost:5000)')
            else:
                self.set_status('Flask falhou ao iniciar')
                messagebox.showerror('Flask', 'Servidor terminou imediatamente. Veja logs.')
        except Exception as e:
            messagebox.showerror('Erro', str(e))
            self.set_status('erro ao iniciar Flask')

    def stop_flask(self):
        if not self.flask_proc:
            messagebox.showinfo('Flask', 'Nenhum servidor Flask controlado por esta GUI')
            return
        try:
            if self.flask_proc.poll() is None:
                self.flask_proc.terminate()
                # espera terminar
                try:
                    self.flask_proc.wait(timeout=3)
                except Exception:
                    try:
                        self.flask_proc.kill()
                    except Exception:
                        pass
            self.set_status('Flask parado')
            messagebox.showinfo('Flask', 'Servidor Flask parado')
            self.flask_proc = None
        except Exception as e:
            messagebox.showerror('Erro', str(e))
            self.set_status('erro ao parar Flask')

    def _stream_flask_output(self, proc):
        try:
            if not proc.stdout:
                return
            for line in proc.stdout:
                self._append_log(line)
        except Exception:
            pass

    def open_web_ui(self):
        webbrowser.open('http://localhost:5000')

    def open_sketch(self, proj_path):
        # tenta abrir arquivo .ino na pasta do projeto Arduino
        for fname in ('controller.ino', 'sketch.ino'):
            p = os.path.join(proj_path, fname)
            if os.path.exists(p):
                try:
                    os.startfile(p)
                    return
                except Exception as e:
                    messagebox.showerror('Erro', str(e))
                    return
        messagebox.showinfo('Info', 'Sketch Arduino (.ino) não encontrado nesta pasta')


    def run_simulator(self, proj_path, mode: str = None):
        """Abre um novo terminal (cmd) e executa `simulator.py` dentro da pasta do projeto."""
        sim = os.path.join(proj_path, 'simulator.py')
        if not os.path.exists(sim):
            messagebox.showerror('Erro', f"simulator.py não encontrado em: {proj_path}")
            return

        # Prioriza Python da venv do projeto se existir
        venv_py = os.path.join(proj_path, '.venv', 'Scripts', 'python.exe')
        if os.path.exists(venv_py):
            python_exec = venv_py
        else:
            python_exec = sys.executable or shutil.which('python') or shutil.which('py')

        if not python_exec:
            messagebox.showerror('Erro', 'Python não encontrado no sistema.')
            return

        # Monta lista de argumentos
        cmd_list = [python_exec, sim]
        if mode:
            cmd_list += ['--mode', mode]

        # Tentar abrir nova janela de console de forma confiável no Windows usando cmd /k
        try:
            if os.name == 'nt':
                # Chama diretamente o python em nova console usando CREATE_NEW_CONSOLE
                args = [python_exec, sim]
                if mode:
                    args += ['--mode', mode]
                creation = getattr(subprocess, 'CREATE_NEW_CONSOLE', 0)
                subprocess.Popen(args, cwd=proj_path, creationflags=creation)
            else:
                # Em outros sistemas, executa diretamente o Python com argumentos
                subprocess.Popen(cmd_list, cwd=proj_path)

            self.set_status('Simulador iniciado')
        except Exception as e:
            messagebox.showerror('Erro', str(e))
            self.set_status('erro ao iniciar simulador')


    def _start_process_in_console(self, proj_path, script_name, extra_args=None):
        """Helper: inicia um script Python em nova console usando python da venv do projeto quando disponível."""
        script_path = os.path.join(proj_path, script_name)
        if not os.path.exists(script_path):
            messagebox.showerror('Erro', f"{script_name} não encontrado em: {proj_path}")
            return False

        venv_py = os.path.join(proj_path, '.venv', 'Scripts', 'python.exe')
        if os.path.exists(venv_py):
            python_exec = venv_py
        else:
            python_exec = sys.executable or shutil.which('python') or shutil.which('py')

        if not python_exec:
            messagebox.showerror('Erro', 'Python não encontrado no sistema.')
            return False

        args = [python_exec, script_path]
        if extra_args:
            args += extra_args

        try:
            creation = getattr(subprocess, 'CREATE_NEW_CONSOLE', 0)
            if os.name == 'nt':
                subprocess.Popen(args, cwd=proj_path, creationflags=creation)
            else:
                subprocess.Popen(args, cwd=proj_path)
            return True
        except Exception as e:
            messagebox.showerror('Erro', str(e))
            return False


    def run_project15_device(self, proj_path):
        ok = self._start_process_in_console(proj_path, 'simulated_device.py')
        if ok:
            self.set_status('Sim Device iniciado')


    def run_project15_host(self, proj_path):
        ok = self._start_process_in_console(proj_path, 'host_tool.py')
        if ok:
            self.set_status('Host Tool iniciado')


    def run_project15_both(self, proj_path):
        # start device first
        started = self._start_process_in_console(proj_path, 'simulated_device.py')
        time.sleep(0.3)
        started2 = self._start_process_in_console(proj_path, 'host_tool.py')
        if started and started2:
            self.set_status('Device + Host iniciados')


    def find_app_py(self, start_path):
        """Procura por um arquivo app.py em start_path, em subpastas imediatas e na raiz do projeto."""
        # Se start_path for arquivo app.py
        try:
            if os.path.isfile(start_path) and start_path.endswith('app.py'):
                return start_path
            # Se start_path é uma pasta
            if os.path.isdir(start_path):
                candidate = os.path.join(start_path, 'app.py')
                if os.path.exists(candidate):
                    return candidate
        except Exception:
            pass
        # procurar por Projeto13_RaspberryPi
        try:
            p13 = os.path.join(BASE_DIR, 'Projeto13_RaspberryPi')
            cand = os.path.join(p13, 'app.py')
            if os.path.exists(cand):
                return cand
        except Exception:
            pass
        # procurar em subpastas imediatas por app.py
        try:
            for name in os.listdir(BASE_DIR):
                full = os.path.join(BASE_DIR, name)
                if os.path.isdir(full):
                    cand = os.path.join(full, 'app.py')
                    if os.path.exists(cand):
                        return cand
        except Exception:
            pass
        return None


if __name__ == '__main__':
    app = App()
    app.mainloop()
