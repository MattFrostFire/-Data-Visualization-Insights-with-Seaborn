import seaborn as sns
import pandas as pd

# Load the exercise dataset (Assuming Exercise_Data.csv is in your directory)
# For this example, we use the built-in 'exercise' dataset which matches the prompt
exercise = sns.load_dataset('exercise')

# 1a. Heatmap of Pulse Data
# Note: Heatmaps require a matrix format (pivot table)
pulse_matrix = exercise.pivot_table(index='diet', columns='kind', values='pulse')

sns.set_theme(style="whitegrid")
g1 = sns.heatmap(pulse_matrix, annot=True, cmap='YlGnBu')
g1.set_title('Average Pulse by Diet and Exercise Type')
g1.set_xlabel('Type of Exercise')
g1.set_ylabel('Diet Type')

# 1b. Categorical Plot
g2 = sns.catplot(data=exercise, x="kind", y="pulse", hue="diet", kind="box")
g2.set_axis_labels("Exercise Type", "Pulse (BPM)")
g2.fig.suptitle("Pulse Distribution by Diet and Exercise", y=1.03)
'''**Conclusions for Students**

*Exercise Intensity:* Harder exercise (running) significantly increases your heart rate compared to walking or resting.


*Dietary Impact:* Students on a "low fat" diet often show different resting and active heart rates compared to those on a "no fat" diet, suggesting that what we eat changes how our body handles physical activity.'''

planets = sns.load_dataset('planets')

# --- Relational Plots ---
# 1. Distance vs Year (Scatter)
sns.relplot(data=planets, x="year", y="distance", hue="method", kind="scatter")
# 2. Orbital Period vs Mass (Line)
sns.relplot(data=planets, x="orbital_period", y="mass", kind="line")

# --- Distributional Plots ---
# 1. Histogram of discovery years
sns.displot(data=planets, x="year", kde=True)
# 2. KDE plot of planetary mass
sns.displot(data=planets, x="mass", kind="kde")

# --- Categorical Plots ---
# 1. Count of planets discovered by method
sns.catplot(data=planets, x="method", kind="count", aspect=2).set_xticklabels(rotation=45)
# 2. Distribution of distance by method
sns.catplot(data=planets, x="method", y="distance", kind="violin", aspect=2).set_xticklabels(rotation=45)

'''*Notable Observations*

The Categorical Count Plot best illustrates how the "Radial Velocity" and "Transit" methods dominate planetary discovery. It shows a massive disparity in technology, where certain methods are far more effective at finding exoplanets than others.'''