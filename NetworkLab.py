import tkinter as tk
from tkinter import ttk, messagebox
import socket
import ntplib
from datetime import datetime

def log(message):
    log_text.insert(tk.END, message + "\n")
    log_text.see(tk.END)

# -----------------------------
# Funciones DNS
# -----------------------------
def dns_resolve():
    query = dns_entry.get().strip()
    if not query:
        messagebox.showerror("Error", "Ingrese un nombre de host o IP")
        return
    try:
        # Detecta si es IP
        parts = query.split(".")
        if all(p.isdigit() and 0 <= int(p) <= 255 for p in parts) and len(parts) == 4:
            # IP -> nombre
            hostname = socket.gethostbyaddr(query)[0]
            log(f"IP {query} → Hostname: {hostname}")
        else:
            # Nombre -> IP
            ip = socket.gethostbyname(query)
            log(f"Hostname {query} → IP: {ip}")
    except Exception as e:
        log(f"ERROR DNS: {str(e)}")

# -----------------------------
# Funciones NTP
# -----------------------------
def ntp_query():
    server = ntp_entry.get().strip()
    if not server:
        messagebox.showerror("Error", "Ingrese un servidor NTP")
        return
    try:
        client = ntplib.NTPClient()
        response = client.request(server, version=3)
        # Convertir timestamp a fecha legible
        timestamp = datetime.fromtimestamp(response.tx_time)
        log(f"Servidor NTP {server} → Hora oficial: {timestamp}")
    except Exception as e:
        log(f"ERROR NTP: {str(e)}")

# -----------------------------
# Ventana principal
# -----------------------------
root = tk.Tk()
root.title("NetworkLab - DNS y NTP")
root.geometry("900x500")

# Frame superior: DNS
frame_dns = ttk.LabelFrame(root, text="DNS Resolver")
frame_dns.pack(fill="x", padx=10, pady=5)

ttk.Label(frame_dns, text="Nombre o IP:").grid(row=0, column=0, padx=5, pady=5)
dns_entry = ttk.Entry(frame_dns, width=40)
dns_entry.grid(row=0, column=1, padx=5, pady=5)
dns_button = ttk.Button(frame_dns, text="Resolver", command=dns_resolve)
dns_button.grid(row=0, column=2, padx=5, pady=5)

# Frame superior: NTP
frame_ntp = ttk.LabelFrame(root, text="Consulta NTP")
frame_ntp.pack(fill="x", padx=10, pady=5)

ttk.Label(frame_ntp, text="Servidor NTP:").grid(row=0, column=0, padx=5, pady=5)
ntp_entry = ttk.Entry(frame_ntp, width=40)
ntp_entry.grid(row=0, column=1, padx=5, pady=5)
ntp_button = ttk.Button(frame_ntp, text="Consultar", command=ntp_query)
ntp_button.grid(row=0, column=2, padx=5, pady=5)

# Frame central: Log / resultados
frame_log = ttk.LabelFrame(root, text="Resultados / Log")
frame_log.pack(fill="both", expand=True, padx=10, pady=5)

log_text = tk.Text(frame_log, wrap="word", bg="#111", fg="#0f0")
log_text.pack(fill="both", expand=True)

# Valores por defecto
dns_entry.insert(0, "google.com")
ntp_entry.insert(0, "pool.ntp.org")

root.mainloop()
