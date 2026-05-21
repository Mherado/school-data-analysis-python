import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from utils.generic import *
from utils.generic import mean_array

data = pd.read_csv('data.csv', sep=';')
hanr = get_column(data,"Հանրահաշիվ")
erkrach = get_column(data,"Երկրաչափություն")
lezu= get_column(data,"Հայոց լեզու")
grak= get_column(data,"Հայ գրականություն")
angl= get_column(data,"Անգլերեն")
fizkult= get_column(data,"Ֆիզկուլտուրա")
hasarak= get_column(data,"Հասարակագիտություն")
patm= get_column(data,"Հայաստանի պատմություն")
nzp= get_column(data,"ՆԶՊ")
dasaran= get_column(data,"դասարան")
class_0 = data[data["դասարան"] == 0]
class_1 = data[data["դասարան"] == 1]
class_2 = data[data["դասարան"] == 2]
means_0 = {
    "Հանրահաշիվ": mean_array(get_column(class_0, "Հանրահաշիվ")),
    "Երկրաչափություն": mean_array(get_column(class_0, "Երկրաչափություն")),
    "Հայոց լեզու": mean_array(get_column(class_0, "Հայոց լեզու")),
    "Հայ գրականություն": mean_array(get_column(class_0, "Հայ գրականություն")),
    "Անգլերեն": mean_array(get_column(class_0, "Անգլերեն")),
    "Ֆիզկուլտուրա": mean_array(get_column(class_0, "Ֆիզկուլտուրա")),
    "Հասարակագիտություն": mean_array(get_column(class_0, "Հասարակագիտություն")),
    "Հայաստանի պատմություն": mean_array(get_column(class_0, "Հայաստանի պատմություն")),
    "ՆԶՊ": mean_array(get_column(class_0, "ՆԶՊ")),
}
means_1 = {
    "Հանրահաշիվ": mean_array(get_column(class_1, "Հանրահաշիվ")),
    "Երկրաչափություն": mean_array(get_column(class_1, "Երկրաչափություն")),
    "Հայոց լեզու": mean_array(get_column(class_1, "Հայոց լեզու")),
    "Հայ գրականություն": mean_array(get_column(class_1, "Հայ գրականություն")),
    "Անգլերեն": mean_array(get_column(class_1, "Անգլերեն")),
    "Ֆիզկուլտուրա": mean_array(get_column(class_1, "Ֆիզկուլտուրա")),
    "Հասարակագիտություն": mean_array(get_column(class_1, "Հասարակագիտություն")),
    "Հայաստանի պատմություն": mean_array(get_column(class_1, "Հայաստանի պատմություն")),
    "ՆԶՊ": mean_array(get_column(class_1, "ՆԶՊ")),
}
means_2 = {
    "Հանրահաշիվ": mean_array(get_column(class_2, "Հանրահաշիվ")),
    "Երկրաչափություն": mean_array(get_column(class_2, "Երկրաչափություն")),
    "Հայոց լեզու": mean_array(get_column(class_2, "Հայոց լեզու")),
    "Հայ գրականություն": mean_array(get_column(class_2, "Հայ գրականություն")),
    "Անգլերեն": mean_array(get_column(class_2, "Անգլերեն")),
    "Ֆիզկուլտուրա": mean_array(get_column(class_2, "Ֆիզկուլտուրա")),
    "Հասարակագիտություն": mean_array(get_column(class_2, "Հասարակագիտություն")),
    "Հայաստանի պատմություն": mean_array(get_column(class_2, "Հայաստանի պատմություն")),
    "ՆԶՊ": mean_array(get_column(class_2, "ՆԶՊ")),
}
group_colors = {
    0: "green",
    1: "red",
    2: "blue"
}
fig, axes = plt.subplots(2, 2, figsize=(18, 12))
axes = axes.flatten()
ax = axes[0]
bars = ax.bar(
    means_0.keys(),
    means_0.values(),
    color=group_colors[0]
)
ax.set_title("Կենսաքիմիա")
ax.set_ylabel("Average Grade")
ax.tick_params(axis='x', rotation=25)
ax.grid(True, axis='y', alpha=0.3)
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.05,
        f"{height:.1f}",
        ha='center'
    )
ax = axes[1]
bars = ax.bar(
    means_1.keys(),
    means_1.values(),
    color=group_colors[1]
)
ax.set_title("Արհեստական բանականություն")
ax.set_ylabel("Average Grade")
ax.tick_params(axis='x', rotation=25)
ax.grid(True, axis='y', alpha=0.3)
for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.05,
        f"{height:.1f}",
        ha='center'
    )
ax = axes[2]
bars = ax.bar(
    means_2.keys(),
    means_2.values(),
    color=group_colors[2]
)
ax.set_title("Ֆիզմաթ")
ax.set_ylabel("Average Grade")
ax.tick_params(axis='x', rotation=25)
ax.grid(True, axis='y', alpha=0.3)
for bar in bars:
    height = bar.get_height()
    ax.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.05,
        f"{height:.1f}",
        ha='center'
    )
ax = axes[3]
overall_means = [
    np.mean(list(means_0.values())),
    np.mean(list(means_1.values())),
    np.mean(list(means_2.values()))
]
bars = ax.bar(
    ["Կենսաքիմիա", "Արհեստական բանականություն", "Ֆիզմաթ"],
    overall_means,
    color=[
        group_colors[0],
        group_colors[1],
        group_colors[2]
    ]
)
ax.set_title("Բոլոր առարկաների միջիններ")
ax.set_ylabel("միջիններ")
ax.grid(True, axis='y', alpha=0.3)

for bar in bars:
    height = bar.get_height()

    ax.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.05,
        f"{height:.2f}",
        ha='center'
    )
plt.tight_layout()
plt.show()
subject_names = list(means_0.keys())
fig, axes = plt.subplots(3, 3, figsize=(20, 14))
axes = axes.flatten()
for i, subject in enumerate(subject_names):
    ax = axes[i]
    values = [
        means_0[subject],
        means_1[subject],
        means_2[subject]
    ]
    bars = ax.bar(
        ["Կենսաքիմիա", "Արհեստական բանականություն", "Ֆիզմաթ"],
        values,
        color=[
            group_colors[0],
            group_colors[1],
            group_colors[2]
        ],
        alpha=0.8
    )
    ax.set_title(subject)
    ax.set_ylabel("միջիններ")
    ax.grid(True, axis='y', alpha=0.3)
    for bar in bars:

        height = bar.get_height()

        ax.text(
            bar.get_x() + bar.get_width()/2,
            height + 0.05,
            f"{height:.1f}",
            ha='center'
        )
plt.tight_layout()
plt.show()
students = get_column(data, "Անուն Ազգանուն Հայրանուն")
subject_columns = [
    "Հանրահաշիվ",
    "Երկրաչափություն",
    "Հայոց լեզու",
    "Հայ գրականություն",
    "Անգլերեն",
    "Ֆիզկուլտուրա",
    "Հասարակագիտություն",
    "Հայաստանի պատմություն",
    "ՆԶՊ"
]

student_means = []
student_colors = []
for i in range(len(data)):
    grades = []
    for subject in subject_columns:
        value = data.iloc[i][subject]
        if pd.isna(value):
            continue
        grades.append(float(value))
    avg = np.mean(grades)
    student_means.append(avg)
    group = data.iloc[i]["դասարան"]
    student_colors.append(
        group_colors.get(group, "black")
    )
plot_data = pd.DataFrame({
    "student": students,
    "mean": student_means,
    "color": student_colors
})
plot_data = plot_data.sort_values(
    by="mean",
    ascending=False
)
plt.figure(figsize=(24, 10))
bars = plt.bar(
    plot_data["student"],
    plot_data["mean"],
    color=plot_data["color"],
    alpha=0.85
)
for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.03,
        f"{height:.1f}",
        ha='center',
        fontsize=8
    )
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='green', label='Կենսաքիմիա'),
    Patch(facecolor='red', label='Արհեստական բանականություն'),
    Patch(facecolor='blue', label='Ֆիզմաթ')
]
plt.legend(handles=legend_elements)
plt.title("Ուսանողների միջին գնահատականները")
plt.xlabel("Ուսանողներ")
plt.ylabel("Միջին գնահատական")
plt.xticks(rotation=90)
plt.grid(True, axis='y', alpha=0.3)
plt.tight_layout()
plt.show()