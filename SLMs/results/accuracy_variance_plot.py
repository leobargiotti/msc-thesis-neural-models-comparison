import re
import argparse
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, FormatStrFormatter

# ---------------------------
# 1. Argomento da riga di comando
# ---------------------------
parser = argparse.ArgumentParser(description="Plot accuracy with variance from Excel file (sheet PLOT)")
parser.add_argument("excel_path", help="Path del file Excel")
args = parser.parse_args()

# ---------------------------
# 2. Lettura file Excel (foglio PLOT)
# ---------------------------
df_raw = pd.read_excel(args.excel_path, sheet_name="PLOT")

# La prima colonna è il contesto
context = df_raw.iloc[:, 0]
models = df_raw.columns[1:]

# ---------------------------
# 3. Estrazione Accuracy e Varianza
# ---------------------------
data = {"Context": context}
for model in models:
    data[model + "_acc"] = df_raw[model].astype(str).apply(
        lambda x: float(re.search(r"Accuracy:\s*([0-9.]+)", x).group(1))
    )
    data[model + "_var"] = df_raw[model].astype(str).apply(
        lambda x: float(re.search(r"Var:\s*([0-9.]+)", x).group(1))
    )

df = pd.DataFrame(data)

# ---------------------------
# 4. Plot con barre d’errore
# ---------------------------
plt.figure(figsize=(20.48, 9.23), dpi=100)

markers = ["D", "s", "^", "o", "+"]  # marker diversi per modello
colors = ["tab:red", "tab:orange", "tab:blue", "tab:cyan"]

for i, (model, marker, color) in enumerate(zip(models, markers, colors)):
    acc = df[model + "_acc"]
    var = df[model + "_var"]

        # Label per legenda
    if i < 2:
        label = model + "\n(Thinking)"
    else:
        label = model + "\n(Not Thinking)"

    plt.errorbar(
        df["Context"],
        acc,
        yerr=var,
        marker=marker,
        color=color,
        capsize=4,   # lunghezza piccole linee sulle barre
        label=label,
        alpha=0.8
    )

plt.xlabel("Context Length")
plt.ylabel("Accuracy")
plt.title("Accuracy vs Context Length (with Variance)")
plt.legend(
    loc='center left',
    bbox_to_anchor=(1, 0.5)
)
plt.grid(True)

plt.ylim(0, 1.09)
plt.gca().yaxis.set_major_locator(MultipleLocator(0.1))
plt.gca().yaxis.set_major_formatter(FormatStrFormatter('%.1f'))

# plt.gca().invert_xaxis()  # ordine decrescente
plt.xticks(df["Context"])

plt.show()