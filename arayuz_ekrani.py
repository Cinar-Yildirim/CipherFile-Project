import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import threading, os, random
import sistem_motoru as motor

pencere = tk.Tk()
pencere.title("Bakircay Vault"); pencere.geometry("560x420"); pencere.resizable(False, False)

bg = tk.Canvas(pencere, width=560, height=420, bg="#000", highlightthickness=0)
bg.pack(fill="both", expand=True)
k, f = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789$+-*/=%#&_.", 14
d = [random.randint(-50, 0) for _ in range(42)]

def matris():
    bg.delete("damla")
    for i, y in enumerate(d):
        x, y_pos = i * f, y * f
        bg.create_text(x, y_pos, text=random.choice(k), fill="#cfc", font=("Consolas", f, "bold"), tags="damla")
        for j in range(1, 8):
            bg.create_text(x, y_pos - j*f, text=random.choice(k), fill=f"#00{max(0, 220-j*30):02x}00", font=("Consolas", f), tags="damla")
        d[i] = random.randint(-20, 0) if y_pos > 420 and random.random() > 0.95 else y + 1
    bg.tag_raise("arayuz"); pencere.after(50, matris)
matris()

def islem(mod):
    dosya = filedialog.askopenfilename(title=f"Select File to {mod}")
    if not dosya: return
    bg.itemconfig(durum, text=f"{mod}ing: {os.path.basename(dosya)}", fill="#f33" if mod=="Encrypt" else "#3cf")
    pb.place(x=0, y=415, width=560, height=5); pb.start(15)
    
    def is_parcacigi():
        try:
            (motor.veriyi_kilitle_bakircay if mod=="Encrypt" else motor.veriyi_coz_bakircay)(dosya)
            pencere.after(0, lambda: bitir("Success! File Ready.", True))
        except Exception as e:
            pencere.after(0, lambda: bitir(str(e), False))
    threading.Thread(target=is_parcacigi, daemon=True).start()

def bitir(msj, ok):
    pb.stop(); pb.place_forget()
    bg.itemconfig(durum, text="System Ready", fill="#0f0")
    messagebox.showinfo("Success", msj) if ok else messagebox.showerror("Error", msj)

# Başlık CIPHERFILE yapıldı ve boyutu büyütüldü
bg.create_text(282, 62, text="CIPHERFILE", font=("Consolas", 32, "bold"), fill="#000", tags="arayuz")
bg.create_text(280, 60, text="CIPHERFILE", font=("Consolas", 32, "bold"), fill="#0f0", tags="arayuz")

durum = bg.create_text(15, 395, text="System Ready", font=("Consolas", 11, "bold"), fill="#0f0", anchor="w", tags="arayuz")

def btn_ekle(y, metin, komut):
    pts = [180,y, 180,y, 380,y, 380,y, 400,y, 400,y+20, 400,y+20, 400,y+25, 400,y+25, 400,y+45, 380,y+45, 380,y+45, 180,y+45, 180,y+45, 160,y+45, 160,y+25, 160,y+25, 160,y+20, 160,y+20, 160,y]
    btn = bg.create_polygon(pts, fill="#002200", outline="#0f0", smooth=True, tags="arayuz")
    txt = bg.create_text(280, y+22, text=metin, fill="#0f0", font=("Consolas", 12, "bold"), tags="arayuz")
    
    def bas(e): bg.move(btn, 0, 2); bg.move(txt, 0, 2); pencere.after(150, lambda: (bg.move(btn, 0, -2), bg.move(txt, 0, -2), komut()))
    for i in (btn, txt):
        bg.tag_bind(i, "<Enter>", lambda e: (bg.itemconfig(btn, fill="#005500"), bg.config(cursor="hand2")))
        bg.tag_bind(i, "<Leave>", lambda e: (bg.itemconfig(btn, fill="#002200"), bg.config(cursor="")))
        bg.tag_bind(i, "<Button-1>", bas)

btn_ekle(160, "🔒 ENCRYPT FILE", lambda: islem("Encrypt"))
btn_ekle(230, "🔓 DECRYPT FILE", lambda: islem("Decrypt"))

stil = ttk.Style(); stil.theme_use('clam')
stil.configure("Horizontal.TProgressbar", troughcolor="#000", bordercolor="#000", background="#0f0")
pb = ttk.Progressbar(pencere, orient="horizontal", mode="indeterminate", style="Horizontal.TProgressbar")

pencere.mainloop()