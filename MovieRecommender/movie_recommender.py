import tkinter as tk
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

base_path = os.path.dirname(__file__)
file_path = os.path.join(base_path, "movies.csv")
data = pd.read_csv(file_path)

data["combined"] = data["genre"] + " " + data["description"]

tfidf = TfidfVectorizer(stop_words="english")
matrix = tfidf.fit_transform(data["combined"])

similarity = cosine_similarity(matrix)

def recommend(event=None):
    movie = entry.get().lower()

    if movie.strip() == "" or movie == placeholder.lower():
        return

    matches = data[data["title"].str.lower().str.contains(movie)]

    result_box.config(state=tk.NORMAL)
    result_box.delete("1.0", tk.END)

    if matches.empty:
        result_box.insert(tk.END, "❌ Movie not found\n")
        result_box.config(state=tk.DISABLED)
        return

    index = matches.index[0]
    distances = list(enumerate(similarity[index]))
    movies_list = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

    for i in movies_list:
        m = data.iloc[i[0]]

        result_box.insert(tk.END, f"🎬 {m.title}\n", "title")
        result_box.insert(tk.END, f"📝 {m.description}\n")
        result_box.insert(tk.END, f"⏱ Runtime: {m.runtime}\n")
        result_box.insert(tk.END, f"⭐ Rating: {m.rating}\n")
        result_box.insert(tk.END, f"📺 Available on: {m.platform}\n")
        result_box.insert(tk.END, "\n" + "-"*40 + "\n\n")

    result_box.config(state=tk.DISABLED)

root = tk.Tk()
root.title("Movie Recommendation System")
root.geometry("450x550")
root.config(bg="#141414")

tk.Label(root, text="🎬 Movie Recommender",
         font=("Arial", 18, "bold"),
         bg="#141414", fg="#E50914").pack(pady=15)

placeholder = "Type movie name..."

entry = tk.Entry(root, width=30, font=("Arial", 12), fg="grey")
entry.pack(pady=10)
entry.insert(0, placeholder)

def on_entry_click(event):
    if entry.get() == placeholder:
        entry.delete(0, tk.END)
        entry.config(fg="black")

def on_focus_out(event):
    if entry.get() == "":
        entry.insert(0, placeholder)
        entry.config(fg="grey")

entry.bind("<FocusIn>", on_entry_click)
entry.bind("<FocusOut>", on_focus_out)

tk.Button(root, text="Recommend",
          command=recommend,
          bg="#E50914", fg="white",
          font=("Arial", 11, "bold")).pack(pady=10)

result_box = tk.Text(root, height=18, width=45,
                     bg="#222222", fg="white",
                     font=("Arial", 11),
                     bd=0)
result_box.pack(pady=10)

result_box.tag_config("title",
                      font=("Arial", 12, "bold"),
                      foreground="#E50914")

result_box.config(state=tk.DISABLED)

root.bind("<Return>", recommend)

root.mainloop()