# Updated script with additional sheet for averaged metrics across sheets
import pandas as pd
import numpy as np
import argparse
from openpyxl import load_workbook
from openpyxl.styles import Alignment

# ----------------------------
# Funzioni metriche (MIGLIORATE)
# ----------------------------
def parse_responses(cell_text):
    if pd.isna(cell_text):
        return []
    text_str = str(cell_text).replace(',', '\n')
    return [r.strip().lower() for r in text_str.splitlines() if r.strip() != '']

def accuracy(cell_text, correct_label):
    responses = parse_responses(cell_text)
    if len(responses) == 0:
        return 0.0
    return sum([r == correct_label.lower() for r in responses]) / len(responses)

def bernoulli_variance(cell_text, correct_label):
    p = accuracy(cell_text, correct_label)
    return p * (1 - p)

def entropy(cell_text):
    responses = parse_responses(cell_text)
    if len(responses) == 0:
        return 0.0
    counts = pd.Series(responses).value_counts(normalize=True)
    return -(counts * np.log2(counts)).sum()

# ----------------------------
# Funzione principale
# ----------------------------
def main(input_file, output_file, label_corretta):
    xls = pd.ExcelFile(input_file)

    # Per accumulare le metriche di ogni riga attraverso tutti i fogli
    all_rows_metrics = []
    global_prompts = None
    modelli_global = None

    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        for sheet_index, sheet_name in enumerate(xls.sheet_names):
            df = pd.read_excel(input_file, sheet_name=sheet_name)

            # Intestazioni
            if sheet_index == 0:
                modelli = df.columns[1:]
                modelli_global = list(modelli)
            else:
                df_first = pd.read_excel(input_file, sheet_name=xls.sheet_names[0])
                modelli = df_first.columns[1:]
                cols_count = len(df.columns)
                new_cols = list(df.columns[:1]) + list(modelli)
                df.columns = new_cols[:cols_count]

            # PULIZIA
            col_prompt = 'PROMPTS' if 'PROMPTS' in df.columns else df.columns[0]
            df = df.dropna(subset=[col_prompt])
            df = df[df[col_prompt].astype(str).str.strip() != '']
            df = df[df[col_prompt].astype(str).str.strip() != 'PROMPTS']
            df.reset_index(drop=True, inplace=True)

            if sheet_index == 0:
                global_prompts = df[col_prompt].tolist()
                # Prepara contenitore: lista di dict per ogni riga
                all_rows_metrics = [ {model: {"acc": [], "var": [], "ent": []} for model in modelli_global} for _ in global_prompts ]

            df_result = pd.DataFrame()
            df_result['PROMPTS'] = df[col_prompt]

            metrics_accumulate = {m: {"acc": [], "var": [], "ent": []} for m in modelli}

            for modello in modelli:
                if modello not in df.columns:
                    continue

                valori_cella = []

                for idx, row in df.iterrows():
                    cell_text = row[modello]
                    acc = accuracy(cell_text, label_corretta)
                    var = bernoulli_variance(cell_text, label_corretta)
                    H   = entropy(cell_text)

                    metrics_accumulate[modello]["acc"].append(acc)
                    metrics_accumulate[modello]["var"].append(var)
                    metrics_accumulate[modello]["ent"].append(H)

                    # Aggiunge alla struttura globale
                    all_rows_metrics[idx][modello]["acc"].append(acc)
                    all_rows_metrics[idx][modello]["var"].append(var)
                    all_rows_metrics[idx][modello]["ent"].append(H)

                    valori_cella.append(f"Accuracy: {acc:.3f}\nVar: {var:.3f}\nEntropy: {H:.3f}")

                df_result[modello] = valori_cella

            # Riga MEDIA
            if len(df_result) > 0:
                media_row = ["MEDIA"]
                for modello in modelli:
                    mean_acc = np.mean(metrics_accumulate[modello]["acc"])
                    mean_var = np.mean(metrics_accumulate[modello]["var"])
                    mean_ent = np.mean(metrics_accumulate[modello]["ent"])
                    media_row.append(f"Accuracy: {mean_acc:.3f}\nVar: {mean_var:.3f}\nEntropy: {mean_ent:.3f}")
                df_result.loc[len(df_result)] = media_row

            df_result.to_excel(writer, sheet_name=sheet_name, index=False)

        # -------------------------------------------------------------
        # NUOVO FOGLIO: medie per riga attraverso tutti i fogli
        # -------------------------------------------------------------
        df_summary = pd.DataFrame()
        df_summary["ROW"] = list(range(1, len(global_prompts) + 1))

        for modello in modelli_global:
            values = []
            for row_metrics in all_rows_metrics:
                acc_mean = np.mean(row_metrics[modello]["acc"]) if row_metrics[modello]["acc"] else 0
                var_mean = np.mean(row_metrics[modello]["var"]) if row_metrics[modello]["var"] else 0
                ent_mean = np.mean(row_metrics[modello]["ent"]) if row_metrics[modello]["ent"] else 0
                values.append(f"Accuracy: {acc_mean:.3f}\nVar: {var_mean:.3f}\nEntropy: {ent_mean:.3f}")
            df_summary[modello] = values

        df_summary.to_excel(writer, sheet_name="SUMMARY_BY_ROW", index=False)

    # FORMATTAZIONE
    wb = load_workbook(output_file)
    for sheet_name in wb.sheetnames:
        ws = wb[sheet_name]
        for row in ws.iter_rows(min_row=1):
            for cell in row:
                cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    wb.save(output_file)

    print(f"Calcolo completato. Risultati salvati in '{output_file}'.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("input_file", type=str)
    parser.add_argument("output_file", type=str)
    parser.add_argument("label", type=str)
    args = parser.parse_args()

    main(args.input_file, args.output_file, args.label)