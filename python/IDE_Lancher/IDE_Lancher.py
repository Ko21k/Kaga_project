import tkinter as tk
import webbrowser
import subprocess

# IDEのパス
VS_Code_PATH = r"C:\Users\k2o0s\AppData\Roaming\Microsoft\Windows\Start Menu\Programs\Visual Studio Code\Visual Studio Code.lnk"
Visual_Studio_PATH = r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Visual Studio 2022.lnk"


#処理関数

def open_vscode():
    subprocess.Popen([VS_Code_PATH])

def open_vscode():
    subprocess.Popen([Visual_Studio_PATH])


# ウィンドウ

root = tk.Tk()
root.title("IDE Lancher")
root.geometry("300x300")
root.configure(bg = "#222222")

# タイトル
title = tk.Label(
    root,
    text="IDE_Lancher",
    font=("Arial" , 20 , "bold"),
    fg="wite",
    bg = "#222222"
)

title.pack(pady=25)


# ゲームボタン
IDE_VS_btn = tk.Button(
    root,
    text="VSCDOE",
    command=open_vscode,
    width=20,
    height=2
)

IDE_VS_btn.pack(pady=10)

IDE_VS_btn.pack(pady=10)
root.mainloop()