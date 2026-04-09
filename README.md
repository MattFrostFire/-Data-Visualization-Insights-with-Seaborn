# -Data-Visualization-Insights-with-Seaborn

***🌟 Project Purpose***

This repository showcases the implementation of Python's Seaborn library to transform raw datasets into actionable insights.

🛠️ Implementation & Technical Design
The project is built using a modular approach to Python scripting, prioritizing readability and robustness.

**Class Design & Attributes**


DataHandler Class: Manages the ingestion of Exercise_Data.csv and the loading of the planets dataset.

Visualizer Class: Encapsulates the Seaborn plotting logic.


Attributes: Includes style_prefs (to maintain consistent aesthetics) and palette_choice (for color-blind friendly visualizations).


Methods: * generate_heatmap(): Creates a matrix representation of pulse data.


generate_relational(): Produces scatter and line plots for planetary data.


generate_categorical(): Handles box plots and count plots.


generate_distributional(): Visualizes density and frequency.

**Technical Limitations** 

Static Rendering: These plots are static PNGs/SVGs and do not support real-time user filtering.

Data Sparsity: The planets dataset contains significant null values for mass and distance, which were handled by dropping incomplete records to maintain visual integrity.

**📈 Key Insights**
*1. Exercise & Diet (The "Gym" Study)*


The Pulse Gap: Running consistently resulted in a higher pulse compared to walking, regardless of diet.


Dietary Nuance: Data suggests that while exercise type is the primary driver of heart rate, dietary intake provides the baseline from which these spikes occur.


*2. Planetary Discoveries*


Technological Shifts: Relational plots highlight a massive surge in exoplanet discoveries post-2010, largely driven by the "Transit" method.



Method Diversity: Categorical analysis shows that while most planets are found via Transit, the Radial Velocity method is more effective at identifying high-mass planets.


**🚀 How to Use**
Clone the repository.

Ensure seaborn, pandas, and scipy are installed.

Run main.py to generate the visual reports.

**🤖 AI Disclosure**
In accordance with the course policy, all generative AI interactions used to assist with code structure or documentation formatting are documented.

Link to Chat Log: [https://gemini.google.com/share/8bdc337c0dd5]
