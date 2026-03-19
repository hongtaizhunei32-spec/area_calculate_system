import tkinter as tk
from tkinter import ttk

# 図形ごとの公式
formulas = {
    "長方形": "たて × よこ",
    "三角形": "底辺 × 高さ ÷ 2",
    "円": "半径 × 半径 × 3.14"
}

# 図形ごとの説明文
descriptions = {
    "長方形": "面積は、たてとよこをかけて求めます。",
    "三角形": "面積は、底辺と高さをかけてから2で割って求めます。",
    "円": "面積は、半径を2回かけてから3.14をかけて求めます。"
}

# 図形を描く関数
def draw_shape(shape):
    canvas.delete("all")

    if shape == "長方形":
        canvas.create_rectangle(80, 50, 220, 140, outline="black", width=2)
        canvas.create_text(150, 30, text="長方形", font=("Arial", 12))
        canvas.create_text(150, 155, text="よこ", font=("Arial", 10))
        canvas.create_text(55, 95, text="たて", font=("Arial", 10))

    elif shape == "三角形":
        canvas.create_polygon(70, 140, 230, 140, 150, 50, outline="black", fill="", width=2)
        canvas.create_text(150, 30, text="三角形", font=("Arial", 12))
        canvas.create_text(150, 155, text="底辺", font=("Arial", 10))
        canvas.create_text(250, 95, text="高さ", font=("Arial", 10))
        canvas.create_line(150, 50, 150, 140, dash=(4, 2))

    elif shape == "円":
        canvas.create_oval(80, 40, 220, 180, outline="black", width=2)
        canvas.create_text(150, 20, text="円", font=("Arial", 12))
        canvas.create_line(150, 110, 220, 110)
        canvas.create_text(150, 95, text="半径", font=("Arial", 10))

# 図形を変えた時に表示を更新
def update_formula(*args):
    shape = shape_var.get()
    formula_label.config(text=f"公式: {formulas[shape]}")
    description_label.config(text=f"説明: {descriptions[shape]}")
    draw_shape(shape)

    process_label.config(text="式: ")
    result_label.config(text="計算結果: ")

    if shape == "長方形":
        label1.config(text="たて")
        label2.config(text="よこ")
        entry2.config(state="normal")

    elif shape == "三角形":
        label1.config(text="底辺")
        label2.config(text="高さ")
        entry2.config(state="normal")

    elif shape == "円":
        label1.config(text="半径")
        label2.config(text="使わない")
        entry2.delete(0, tk.END)
        entry2.config(state="disabled")

# 面積計算
def calc_area():
    try:
        shape = shape_var.get()
        num1 = float(entry1.get())

        if shape == "長方形":
            num2 = float(entry2.get())
            area = num1 * num2
            process_label.config(text=f"式: {num1} × {num2} = {area}")
            description_label.config(
                text=f"説明: 長方形の面積は、たて {num1} と よこ {num2} をかけて求めます。"
            )

        elif shape == "三角形":
            num2 = float(entry2.get())
            area = num1 * num2 / 2
            process_label.config(text=f"式: {num1} × {num2} ÷ 2 = {area}")
            description_label.config(
                text=f"説明: 三角形の面積は、底辺 {num1} と 高さ {num2} をかけてから2で割って求めます。"
            )

        elif shape == "円":
            area = num1 * num1 * 3.14
            process_label.config(text=f"式: {num1} × {num1} × 3.14 = {area}")
            description_label.config(
                text=f"説明: 円の面積は、半径 {num1} を2回かけてから3.14をかけて求めます。"
            )

        result_label.config(text=f"計算結果: {area}")

    except ValueError:
        process_label.config(text="式: 入力エラー")
        result_label.config(text="計算結果: 数字を正しく入力してください")
        description_label.config(text="説明: 数字を入れてから計算してください。")

# ウィンドウ作成
root = tk.Tk()
root.title("面積計算＆公式確認ツール")
root.geometry("520x700")

# タイトル
title_label = tk.Label(root, text="面積計算＆公式確認ツール", font=("Arial", 16))
title_label.pack(pady=10)

# 図形選択
shape_var = tk.StringVar(value="長方形")

shape_frame = tk.Frame(root)
shape_frame.pack(pady=5)

shape_title = tk.Label(shape_frame, text="図形を選ぶ")
shape_title.pack()

shape_box = ttk.Combobox(
    shape_frame,
    textvariable=shape_var,
    values=["長方形", "三角形", "円"],
    state="readonly"
)
shape_box.pack()

# 公式表示
formula_label = tk.Label(root, text="公式: たて × よこ", font=("Arial", 12))
formula_label.pack(pady=10)

# 図形表示
canvas = tk.Canvas(root, width=300, height=220, bg="white")
canvas.pack(pady=10)

# 入力欄
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

label1 = tk.Label(input_frame, text="たて")
label1.grid(row=0, column=0, padx=5, pady=5)

entry1 = tk.Entry(input_frame)
entry1.grid(row=0, column=1, padx=5, pady=5)

label2 = tk.Label(input_frame, text="よこ")
label2.grid(row=1, column=0, padx=5, pady=5)

entry2 = tk.Entry(input_frame)
entry2.grid(row=1, column=1, padx=5, pady=5)

# 計算ボタン
calc_button = tk.Button(root, text="計算する", command=calc_area)
calc_button.pack(pady=10)

# 式表示
process_label = tk.Label(root, text="式: ", font=("Arial", 12))
process_label.pack(pady=10)

# 結果表示
result_label = tk.Label(root, text="計算結果: ", font=("Arial", 12))
result_label.pack(pady=10)

# 説明表示
description_label = tk.Label(
    root,
    text="説明: 面積は、図形ごとの公式を使って求めます。",
    font=("Arial", 11),
    wraplength=450,
    justify="left"
)
description_label.pack(pady=15)

# 初期表示
shape_var.trace_add("write", update_formula)
draw_shape("長方形")

# 画面開始
root.mainloop()