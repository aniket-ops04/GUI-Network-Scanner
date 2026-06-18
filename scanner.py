import tkinter as tk
from tkinter import filedialog
import subprocess
import threading

# ---------------- WINDOW ---------------- #

root = tk.Tk()
root.title("Cyber Security Network Scanner")
root.geometry("900x650")
root.configure(bg="#1e1e1e")

# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="Cyber Security Network Scanner",
    font=("Arial", 22, "bold"),
    bg="#1e1e1e",
    fg="#00ff00"
)
title.pack(pady=15)

# ---------------- INPUT ---------------- #

ip_label = tk.Label(
    root,
    text="Target IP / Network:",
    font=("Arial", 12),
    bg="#1e1e1e",
    fg="white"
)
ip_label.pack()

ip_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 12)
)

ip_entry.pack(pady=5)
ip_entry.insert(0, "192.168.1.0/24")

# ---------------- RESULTS FRAME ---------------- #

frame = tk.Frame(root, bg="#1e1e1e")
frame.pack(fill="both", expand=True, padx=20, pady=10)

scrollbar = tk.Scrollbar(frame)

result_box = tk.Text(
    frame,
    bg="black",
    fg="#00ff00",
    insertbackground="white",
    font=("Consolas", 11),
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=result_box.yview)

scrollbar.pack(side="right", fill="y")
result_box.pack(side="left", fill="both", expand=True)

# ---------------- FUNCTIONS ---------------- #

def network_scan():

    target = ip_entry.get().strip()

    result_box.delete(1.0, tk.END)

    result_box.insert(
        tk.END,
        f"Scanning Network: {target}\n\n"
    )

    try:

        result = subprocess.run(
            ["nmap", "-sn", "-T4", target],
            capture_output=True,
            text=True
        )

        hosts_found = 0

        result_box.insert(
            tk.END,
            "========== ACTIVE HOSTS ==========\n\n"
        )

        for line in result.stdout.splitlines():

            if "Nmap scan report for" in line:

                host = line.replace(
                    "Nmap scan report for ",
                    ""
                )

                result_box.insert(
                    tk.END,
                    f"✓ {host}\n"
                )

                hosts_found += 1

        result_box.insert(
            tk.END,
            f"\n\nHosts Found: {hosts_found}\n"
        )

        result_box.insert(
            tk.END,
            "\nNetwork Scan Complete!"
        )

    except Exception as e:

        result_box.insert(
            tk.END,
            f"\nError: {e}"
        )


def port_scan():

    target = ip_entry.get().strip()

    result_box.delete(1.0, tk.END)

    result_box.insert(
        tk.END,
        f"Scanning Ports on {target}\n\n"
    )

    try:

        result = subprocess.run(
            ["nmap", "-sV", "-T4", target],
            capture_output=True,
            text=True
        )

        result_box.insert(
            tk.END,
            result.stdout
        )

    except Exception as e:

        result_box.insert(
            tk.END,
            f"\nError: {e}"
        )


def threaded_network_scan():

    threading.Thread(
        target=network_scan,
        daemon=True
    ).start()


def threaded_port_scan():

    threading.Thread(
        target=port_scan,
        daemon=True
    ).start()


def save_results():

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if filename:

        with open(filename, "w") as file:

            file.write(
                result_box.get(
                    1.0,
                    tk.END
                )
            )

# ---------------- BUTTONS ---------------- #

button_frame = tk.Frame(
    root,
    bg="#1e1e1e"
)

button_frame.pack(pady=10)

scan_button = tk.Button(
    button_frame,
    text="Network Scan",
    width=15,
    command=threaded_network_scan
)

scan_button.grid(
    row=0,
    column=0,
    padx=5
)

port_button = tk.Button(
    button_frame,
    text="Port Scan",
    width=15,
    command=threaded_port_scan
)

port_button.grid(
    row=0,
    column=1,
    padx=5
)

save_button = tk.Button(
    button_frame,
    text="Save Results",
    width=15,
    command=save_results
)

save_button.grid(
    row=0,
    column=2,
    padx=5
)

# ---------------- START APP ---------------- #

root.mainloop()
