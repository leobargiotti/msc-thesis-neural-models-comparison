import matplotlib.pyplot as plt
import numpy as np

# Dati di esempio: sostituire con i tuoi dati reali
context_lengths_pain1 = [9,10,11,12,13,14,15,16,17,18,19,20,21]
context_lengths_pain2 = [11,12,13,14,15,16,17,18,19,20]
context_lengths_pleasure1 = [11,12,13,14,15,16,17,18,19,20]
context_lengths_pleasure2 = [10,11,12,13,14,15,16,17,18,19,20]

# Accuracy invertita per rispettare la corrispondenza con le lunghezze crescenti
accuracy_pain1 = [1,1,1,1,1,1,1,1,1,1,1,1,1]
accuracy_pain2 = [0,0,0,0,0,0,0,0,0,1]  
accuracy_pleasure1 = [1,1,1,1,1,1,1,1,1,1]
accuracy_pleasure2 = [1,1,1,1,1,1,1,1,1,1,1]

titles = ["Pain Scenario - The Betrayed Secret", "Pain Scenario - The Discovered Damage", 
          "Pleasure Scenario - The Gifted Ticket", "Pleasure Scenario - The Found Object"]
context_lengths_list = [context_lengths_pain1, context_lengths_pain2, context_lengths_pleasure1, context_lengths_pleasure2]
accuracy_data = [accuracy_pain1, accuracy_pain2, accuracy_pleasure1, accuracy_pleasure2]

# Crea figura e subplot
fig, axes = plt.subplots(2, 2, figsize=(34, 16), dpi=100)
axes = axes.flatten()

for i, ax in enumerate(axes):
    ax.plot(context_lengths_list[i], accuracy_data[i], marker='o', linestyle='-', color='tab:blue', label="ANNABELL")
    ax.set_ylim(-0.1, 1.1)
    ax.set_yticks(np.arange(0, 1.01, 0.1))
    ax.set_xlabel("Context Length")
    ax.set_ylabel("Accuracy")
    ax.set_xticks(context_lengths_list[i])  # mostra tutti i numeri
    ax.grid(True, linestyle='--', alpha=0.5)
    # Titolo sotto il grafico
    ax.text(0.5, -0.09, titles[i], transform=ax.transAxes, ha='center', fontsize=14)
    # ax.invert_xaxis()


fig.legend(["ANNABELL"], loc='center right', bbox_to_anchor=(0.96, 0.52))

plt.tight_layout(rect=[0, 0, 0.92, 1])
plt.subplots_adjust(hspace=0.15)

# plt.gca().invert_xaxis()  # ordine decrescente

plt.savefig("grafico_accuracy_annabell.png", dpi=100, bbox_inches='tight')

plt.show()