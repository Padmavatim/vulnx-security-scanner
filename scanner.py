import socket
import threading
from tkinter import *
from tkinter import ttk, messagebox
from datetime import datetime

# ---------------- WINDOW ---------------- #

root = Tk()
root.title("VulnX Security Scanner")
root.geometry("900x650")
root.config(bg="#0a0f0d")

# ---------------- TITLE ---------------- #

title = Label(
    root,
    text="VulnX Security Scanner",
    font=("Consolas", 26, "bold"),
    fg="#00ff88",
    bg="#0a0f0d"
)
title.pack(pady=15)

subtitle = Label(
    root,
    text="Mini Cybersecurity Vulnerability Scanner",
    font=("Consolas", 12),
    fg="#94ffcf",
    bg="#0a0f0d"
)
subtitle.pack()

# ---------------- INPUT ---------------- #

frame = Frame(root, bg="#0a0f0d")
frame.pack(pady=20)

Label(
    frame,
    text="Target IP / Website:",
    font=("Consolas", 12),
    fg="white",
    bg="#0a0f0d"
).grid(row=0, column=0, padx=10)

target_entry = Entry(
    frame,
    width=30,
    font=("Consolas", 12),
    bg="#101820",
    fg="#00ff88",
    insertbackground="white"
)
target_entry.grid(row=0, column=1)

# ---------------- RESULT BOX ---------------- #

result_box = Text(
    root,
    height=20,
    width=95,
    bg="#101820",
    fg="#00ff88",
    font=("Consolas", 10)
)
result_box.pack(pady=20)
# ---------------- PROGRESS BAR ---------------- #

progress = ttk.Progressbar(
    root,
    orient=HORIZONTAL,
    length=400,
    mode='determinate'
)
progress.pack(pady=10)

# ---------------- SECURITY SCORE ---------------- #

score_label = Label(
    root,
    text="Security Score: --",
    font=("Consolas", 16, "bold"),
    fg="cyan",
    bg="#0a0f0d"
)
score_label.pack()

# ---------------- PORT DATA ---------------- #

ports = {
    21: ("FTP", "Medium Risk"),
    22: ("SSH", "Safe"),
    23: ("Telnet", "High Risk"),
    25: ("SMTP", "Medium Risk"),
    53: ("DNS", "Safe"),
    80: ("HTTP", "Medium Risk"),
    443: ("HTTPS", "Safe")
}

open_ports = []

# ---------------- SCAN FUNCTION ---------------- #

def scan():

    result_box.delete(1.0, END)
    open_ports.clear()

    target = target_entry.get()

    progress['value'] = 0
    root.update_idletasks()

    for i in range(1, 101, 10):
        progress['value'] = i
        result_box.insert(END, f"[+] Scanning... {i}%\n")
        root.update_idletasks()
        root.after(100)

    if target == "":
        messagebox.showerror("Error", "Enter Target IP or Website")
        return

    for port in ports:

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            connection = s.connect_ex((target, port))

            if connection == 0:

                service, risk = ports[port]

                open_ports.append(port)

                result_box.insert(
                    END,
                    f"[OPEN] Port {port} ({service}) --> {risk}\n"
                )

                if risk == "High Risk":
                    score -= 30

                elif risk == "Medium Risk":
                    score -= 10

            s.close()

        except:
            result_box.insert(END, "\n[!] Invalid Target\n")
            return

    # Security Score

    if score >= 80:
        color = "#00ff88"

    elif score >= 50:
        color = "yellow"

    else:
        color = "red"

    score_label.config(
        text=f"Security Score: {score}/100",
        fg=color
    )

    # Suggestions

    result_box.insert(END, "\n\n[ Security Suggestions ]\n")

    if 23 in open_ports:
        result_box.insert(
            END,
            "- Disable Telnet and use SSH instead.\n"
        )

    if 21 in open_ports:
        result_box.insert(
            END,
            "- FTP is insecure. Use SFTP.\n"
        )

    if 80 in open_ports:
        result_box.insert(
            END,
            "- Use HTTPS instead of HTTP.\n"
        )

    if len(open_ports) == 0:
        result_box.insert(
            END,
            "- No risky ports detected.\n"
        )

    # Generate Report

    now = datetime.now()

    report = open("scan_report.txt", "w")

    report.write("VulnX Security Report\n")
    report.write("=========================\n\n")

    report.write(f"Target: {target}\n")
    report.write(f"Date: {now}\n\n")

    report.write("Open Ports:\n")

    for p in open_ports:
        report.write(f"Port {p}\n")

    report.write(f"\nSecurity Score: {score}/100\n")

    report.close()
    progress['value'] = 100

    result_box.insert(
        END,
        "\n[+] Report Generated: scan_report.txt\n"
    )

# ---------------- BUTTON ---------------- #

scan_btn = Button(
    root,
    text="START SCAN",
    command=scan,
    font=("Consolas", 14, "bold"),
    bg="#00ff88",
    fg="black",
    padx=20,
    pady=10,
    cursor="hand2"
)
scan_btn.pack(pady=20)

# ---------------- FOOTER ---------------- #

footer = Label(
    root,
    text="Designed by Padmavati 💙",
    font=("Consolas", 10),
    fg="#94ffcf",
    bg="#0a0f0d"
)
footer.pack(side=BOTTOM, pady=10)

root.mainloop()