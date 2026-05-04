import re
import argparse
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# 1. Argomento da riga di comando
# ---------------------------
parser = argparse.ArgumentParser(description="Plot Entropy from Excel file (sheet PLOT)")
parser.add_argument("excel_path", help="Path del file Excel")
args = parser.parse_args()

# ---------------------------
# 2. Lettura file Excel (foglio PLOT)
# ---------------------------
df_raw = pd.read_excel(args.excel_path, sheet_name="PLOT")
context = df_raw.iloc[:, 0]
models = df_raw.columns[1:]

# ---------------------------
# 3. Estrazione Entropia
# ---------------------------
data = {"Context": context}

for model in models:
    data[model] = df_raw[model].astype(str).apply(
        lambda x: float(re.search(r"Entropy:\s*([0-9.]+)", x).group(1))
    )

df = pd.DataFrame(data)

# 🔹 ordina per Context crescente
df = df.sort_values(by="Context")

# ---------------------------
# 4. Plot Entropia (solo punti, niente segmenti)
# ---------------------------
plt.figure(figsize=(20, 9))
markers = ["D", "s", "^", "o", "+"]
colors = ["tab:red", "tab:orange", "tab:blue", "tab:cyan"]

for i, (model, marker, color) in enumerate(zip(models, markers, colors)):

        # Label per legenda
    if i < 2:
        label = model + "\n(Thinking)"
    else:
        label = model + "\n(Not Thinking)"

    plt.plot(
        df["Context"],
        df[model],
        marker=marker,
        color=color,
        linestyle="--",   # 👈 niente linee tra i punti
        alpha=0.8,
        label=label
    )

plt.xlabel("Context Length")
plt.ylabel("Entropy")
plt.title("Entropy vs Context Length")
plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))
plt.grid(True)
plt.xticks(df["Context"])

plt.tight_layout()
plt.show()