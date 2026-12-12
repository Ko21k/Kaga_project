
import tkinter as tk
import webbrowser
import subprocess

# ゲームの実行ファイル
GAME_PATH = r"Blank"

def open_youtube():
    webbrowser.open("https://www.youtube.com")

def open_game():
    subprocess.Popen([GAME_PATH])

def open_google():
    webbrowser.open("https://www.google.com")

def exit_app():
    root.destroy()

# ウィンドウ作成
root = tk.Tk()
root.title("My Launcher")
root.geometry("400x400")
root.configure(bg="#222222")

# タイトル
title = tk.Label(
    root,
    text="MY LAUNCHER",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#222222"
)
title.pack(pady=25)

# YouTubeボタン
youtube_btn = tk.Button(
    root,
    text="YouTube",
    command=open_youtube,
    width=20,
    height=2
)
youtube_btn.pack(pady=10)

# Googleボタン
youtube_btn = tk.Button(
    root,
    text="Google",
    command=open_google,
    width=20,
    height=2
)

youtube_btn.pack(pady=10)
# ゲームボタン
game_btn = tk.Button(
    root,
    text="GAME START",
    command=open_game,
    width=20,
    height=2
)
game_btn.pack(pady=10)

# ゲームボタン
game_btn = tk.Button(
    root,
    text="終了",
    command=exit_app,
    width=20,
    height=2
)
game_btn.pack(pady=10)
root.mainloop()
