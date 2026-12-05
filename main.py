<<<<<<< HEAD
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

normal_test_data = np.loadtxt("dataset/d00_te.dat")
print(normal_test_data)

faulty_test_data = np.loadtxt("dataset/d01_te.dat")
print(faulty_test_data)

normal_data_shape = np.shape(normal_test_data)
print(normal_data_shape)

faulty_data_shape = np.shape(faulty_test_data)
print(faulty_data_shape)

np.info(normal_test_data)
np.info(faulty_test_data)

print(np.sum(normal_test_data))
print(np.mean(normal_test_data))
print(np.min(normal_test_data))
print(np.max(normal_test_data))
print(np.std(normal_test_data))
print(np.var(normal_test_data))

print(np.sum(faulty_test_data))
print(np.mean(faulty_test_data))
print(np.min(faulty_test_data))
print(np.max(faulty_test_data))
print(np.std(faulty_test_data))
print(np.var(faulty_test_data))

files = [
        "d00.dat" , "d00_te.dat",
        "d01.dat" , "d01_te.dat",
        "d03.dat" , "d03_te.dat",
        "d04.dat" , "d04_te.dat",
        "d09.dat" , "d09_te.dat",
        "d15.dat" , "d15_te.dat"
]

for file in files:
    data = np.loadtxt("dataset/" + file)
    print(file , data.shape)


# Load the normal dataset
normal_data = np.loadtxt("dataset/d00.dat")
print(normal_data.shape)
normal_data_transpose = normal_data.T
print(normal_data_transpose.shape)


# Load the faulty training datasets
faulty_1 = np.loadtxt("dataset/d01.dat")
faulty_3 = np.loadtxt("dataset/d03.dat")
faulty_4 = np.loadtxt("dataset/d04.dat")
faulty_9 = np.loadtxt("dataset/d09.dat")
faulty_15 = np.loadtxt("dataset/d15.dat")


# Converting into Pandas dataframe
# Assigning column names
column = [f"x{i}" for i in range(1,53)]

normal_df = pd.DataFrame(normal_data_transpose , columns = column)
faulty_1_df = pd.DataFrame(faulty_1 , columns = column)
faulty_3_df = pd.DataFrame(faulty_3 , columns = column)
faulty_4_df = pd.DataFrame(faulty_4 , columns = column)
faulty_9_df = pd.DataFrame(faulty_9 , columns = column)
faulty_15_df = pd.DataFrame(faulty_15 , columns = column)
"""
Why are we doing this?
- Each row represents one observation of the chemical process.
- Each column represents one process variable(We have 52 process variables)
- X1 through X52 are temporary column names. We'll use the official variable descriptions when we verify the dataset documentation.
"""

# EDA for all the datasets
# First for the training data

print("NORMAL TRAINING DATA")
print(normal_df.shape)
print(normal_df.head())
print(normal_df.info())
print(normal_df.describe())
print(normal_df.isnull().sum())
print(np.isnan(normal_data_transpose))
print(np.isinf(normal_data_transpose).sum())
print(normal_df.duplicated().sum())

print(normal_df.sum())
print(normal_df.mean())
print(normal_df.min())
print(normal_df.max())
print(normal_df.std())
print(normal_df.var())



print("FAULTY-1 TRAINING DATA")
print(faulty_1_df.shape)
print(faulty_1_df.head())
print(faulty_1_df.info())
print(faulty_1_df.describe())
print(faulty_1_df.isnull().sum())
print(np.isnan(faulty_1))
print(np.isinf(faulty_1).sum())
print(faulty_1_df.duplicated().sum())

print(faulty_1_df.sum())
print(faulty_1_df.mean())
print(faulty_1_df.min())
print(faulty_1_df.max())
print(faulty_1_df.std())
print(faulty_1_df.var())



print("FAULTY-3 TRAINING DATA")
print(faulty_3_df.shape)
print(faulty_3_df.head())
print(faulty_3_df.info())
print(faulty_3_df.describe())
print(faulty_3_df.isnull().sum())
print(np.isnan(faulty_3))
print(np.isinf(faulty_3).sum())
print(faulty_3_df.duplicated().sum())

print(faulty_3_df.sum())
print(faulty_3_df.mean())
print(faulty_3_df.min())
print(faulty_3_df.max())
print(faulty_3_df.std())
print(faulty_3_df.var())



print("FAULTY-4 TRAINING DATA")
print(faulty_4_df.shape)
print(faulty_4_df.head())
print(faulty_4_df.info())
print(faulty_4_df.describe())
print(faulty_4_df.isnull().sum())
print(np.isnan(faulty_4))
print(np.isinf(faulty_4).sum())
print(faulty_4_df.duplicated().sum())

print(faulty_4_df.sum())
print(faulty_4_df.mean())
print(faulty_4_df.min())
print(faulty_4_df.max())
print(faulty_4_df.std())
print(faulty_4_df.var())



print("FAULTY-9 TRAINING DATA")
print(faulty_9_df.shape)
print(faulty_9_df.head())
print(faulty_9_df.info())
print(faulty_9_df.describe())
print(faulty_9_df.isnull().sum())
print(np.isnan(faulty_9))
print(np.isinf(faulty_9).sum())
print(faulty_9_df.duplicated().sum())

print(faulty_9_df.sum())
print(faulty_9_df.mean())
print(faulty_9_df.min())
print(faulty_9_df.max())
print(faulty_9_df.std())
print(faulty_9_df.var())



print("FAULTY-15 TRAINING DATA")
print(faulty_15_df.shape)
print(faulty_15_df.head())
print(faulty_15_df.info())
print(faulty_15_df.describe())
print(faulty_15_df.isnull().sum())
print(np.isnan(faulty_15))
print(np.isinf(faulty_15).sum())
print(faulty_15_df.duplicated().sum())

print(faulty_15_df.sum())
print(faulty_15_df.mean())
print(faulty_15_df.min())
print(faulty_15_df.max())
print(faulty_15_df.std())
print(faulty_15_df.var())



a = normal_df["x1"]
b = faulty_1_df["x1"]
print(a)
print(b)

print(normal_df.head())
print(faulty_1_df.head())

faulty_1_df.columns = normal_df.columns
faulty_3_df.columns = normal_df.columns
faulty_4_df.columns = normal_df.columns
faulty_9_df.columns = normal_df.columns
faulty_15_df.columns = normal_df.columns
print(faulty_1_df)
print(faulty_1_df.head())
print(faulty_3_df.head())
print(faulty_4_df.head())
print(faulty_9_df.head())
print(faulty_15_df.head())

# Distribution Analysis using Plots
# Histograms --> normal v/s faulty-1
print(normal_df)
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_1_df , x = "x1" , color = "orange" , label = "Faulty-1" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 1" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-3
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_3_df , x = "x1" , color = "green" , label = "Faulty-3" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 3" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x3.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-4
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_4_df , x = "x1" , color = "yellow" , label = "Faulty-4" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 4" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x4.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-9
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_9_df , x = "x1" , color = "red" , label = "Faulty-9" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 9" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x9.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-15
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_15_df , x = "x1" , color = "brown" , label = "Faulty-15" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 15" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x15.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# BOX PLOTS --> Normal v/s faulty-1
merged_data = pd.concat([normal_df["x1"] , faulty_1_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-1"] * len(faulty_1_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 1" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault1_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()
"""
Interpretation of the graph
Parameter	                Observation
Median	          Fault-1 is significantly higher
IQR	              Fault-1 has greater variability
Outliers	         Present in both conditions
Distribution	Normal and Fault-1 are clearly separated

Important finding: X1 appears to be a useful feature for distinguishing Normal from Fault-1 operating conditions.
"""

merged_data = pd.concat([normal_df["x1"] , faulty_3_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-3"] * len(faulty_3_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 3" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault3_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_4_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-4"] * len(faulty_4_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 4" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault4_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_9_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-9"] * len(faulty_9_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 9" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault9_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_15_df["x1"]] , axis = 0)
print(merged_data.shape)
print(pd.DataFrame(merged_data))
print(merged_data)
print(normal_df)
print(faulty_1_df)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-15"] * len(faulty_15_df)})
print(box_data)
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 15" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault15_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# HEATMAP FOR NORMAL DATA
column = [f"x{i}" for i in range(1,53)]
a = normal_df[column].corr()
plt.figure(figsize = (14,12))
sns.heatmap(data = normal_df[column].corr() , cmap = "coolwarm" , vmin = -1 , vmax = 1 , linewidths = 1 , linecolor = "black")
plt.title("Correlation Heatmap - Normal Data" , fontsize = 25 , fontweight = "bold")
plt.tight_layout()
plt.savefig("visualizations/heatmap.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# HEATMAP FOR FAULT-1 DATA
column = [f"x{i}" for i in range(1,53)]
a = faulty_1_df[column].corr()
plt.figure(figsize = (14,12))
sns.heatmap(data = faulty_1_df[column].corr() , cmap = "coolwarm" , vmin = -1 , vmax = 1 , linewidths = 1 , linecolor = "black")
plt.title("Correlation Heatmap - Faulty-1 Data" , fontsize = 25 , fontweight = "bold")
plt.tight_layout()
plt.savefig("visualizations/heatmap_faulty_1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR NORMAL DATA
print(normal_df)
sns.set_context("notebook")
sns.set_style("darkgrid")
sns.pairplot(data = normal_df[["x1" , "x2" , "x3" , "x4"]] , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_normal.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data = normal_df[["x1" , "x2" , "x3" , "x4"]] , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_normal.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR FAULT-1 DATA
sns.set_context("notebook")
sns.set_style("darkgrid")
sns.pairplot(data = faulty_1_df[["x1" , "x2" , "x3" , "x4"]] , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data = faulty_1_df[["x1" , "x2" , "x3" , "x4"]] , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR NORMAL VS FAULT-1
sns.set_context("notebook")
sns.set_style("darkgrid")
combined_data = pd.concat([normal_df.assign(Condition="Normal"),
                           faulty_1_df.assign(Condition="Fault-1")], 
                           ignore_index = True)
sns.pairplot(data = combined_data , vars=["x1", "x2", "x3", "x4"] , hue = "Condition" , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_normal_vs_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data=combined_data[["x1", "x2", "x3", "x4", "Condition"]] , hue = "Condition" , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_normal_vs_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# FEATURE-WISE COMPARISON
combined_data_1 = pd.concat([normal_df.assign(Condition="Normal"),
                           faulty_1_df.assign(Condition="Fault-1"), 
                           faulty_3_df.assign(Condition="Fault-3"), 
                           faulty_4_df.assign(Condition="Fault-4"), 
                           faulty_9_df.assign(Condition="Fault-9"), 
                           faulty_15_df.assign(Condition="Fault-15")], 
                           ignore_index = True)
print(combined_data_1.shape)
print(combined_data_1.to_string())
plt.figure(figsize = (10,7))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = combined_data_1 , x = "Condition" , y = "x1" , hue = "Condition" , palette = "dark" ,legend = False)
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("Feature-wise Comparison: X1 across Normal and Fault Conditions" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/feature_comparison_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# FEATURE-WISE COMPARISON FOR ALL 52 FEATURES

features = [f"x{i}" for i in range(1, 53)]

for feature in features:

    plt.figure(figsize=(10, 7))
    sns.set_style("darkgrid")
    sns.set_context("notebook")

    sns.boxplot(data=combined_data_1 , x="Condition" , y=feature , hue="Condition" , palette="Set1" , legend=False)

    plt.xlabel("Operating Condition", fontsize=13, fontweight="bold")
    plt.ylabel(feature.upper(), fontsize=13, fontweight="bold")

    plt.title(f"Feature-wise Comparison: {feature.upper()} across Normal and Fault Conditions" , fontsize=14 , fontweight="bold")

    plt.tight_layout()
    plt.savefig(f"visualizations/feature_comparison_{feature}.png" , dpi=300 , bbox_inches="tight")

    plt.show()
    plt.close()



# SUMMARY STATISTICS FOR ALL 52 FEATURES
features = [f"x{i}" for i in range(1, 53)]

summary_stats = combined_data_1.groupby("Condition", sort=False)[features].agg(["count", "mean", "median", "std", "min", "max" , "var"])

print(summary_stats)
summary_stats.to_csv("visualizations/feature_summary_statistics.csv")

print("Summary statistics saved successfully!")
print(summary_stats.T)



# FEATURE IDENTIFICATION AND RANKING
features = [f"x{i}" for i in range(1, 53)]

mean_values = combined_data_1.groupby("Condition")[features].mean()
normal_means = mean_values.loc["Normal"]

faults = ["Fault-1", "Fault-3", "Fault-4", "Fault-9", "Fault-15"]

percentage_change = pd.DataFrame(index=features)

for fault in faults:
    percentage_change[fault] = ((mean_values.loc[fault] - normal_means)/ normal_means.abs().replace(0, np.nan)) * 100

# Calculate absolute percentage change for ranking
percentage_change["Average_Change"] = (percentage_change[faults].abs().mean(axis=1))

percentage_change["Maximum_Change"] = (percentage_change[faults].abs().max(axis=1))
ranked_features = percentage_change.sort_values(by="Average_Change" , ascending=False)

print("TOP 15 MOST DISCRIMINATING FEATURES")
print(ranked_features.head(15))

ranked_features.to_csv("visualizations/feature_ranking.csv")
print(ranked_features.head(15).to_string())
print("Feature ranking saved successfully!")



# INDIVIDUAL FAULT-WISE FEATURE RANKING
fault_rankings = {}
for fault in faults:
    change = ((mean_values.loc[fault] - normal_means)/ normal_means.abs().replace(0, np.nan)) * 100

    ranking = pd.DataFrame({"Percentage_Change": change , "Absolute_Change": change.abs()})

    ranking = ranking.sort_values(by="Absolute_Change" , ascending=False)
    fault_rankings[fault] = ranking

    print("\n" + "=" * 45)
    print(f"TOP 5 FEATURES FOR {fault}")
    print("=" * 45)

    print(fault_rankings[fault].head(5).to_string())


# COMBINE ALL FAULT RANKINGS INTO ONE DATAFRAME

all_rankings = []

for fault, ranking in fault_rankings.items():

    temp = ranking.copy()
    temp.index.name = "Feature"
    temp = temp.reset_index()

    temp.insert(0, "Fault", fault)

    temp["Rank"] = range(1, len(temp) + 1)

    all_rankings.append(temp)

final_rankings = pd.concat(all_rankings , ignore_index=True)

final_rankings.to_csv("visualizations/individual_fault_rankings.csv" , index=False)

print("\nAll individual fault rankings saved successfully!")


# Data Preprocessing
# Missing value handling and Removing the missing values

normal_df_missing = normal_df.isnull().sum()
print(normal_df_missing)

faulty_1_df_missing = faulty_1_df.isnull().sum()
print(faulty_1_df_missing)

faulty_3_df_missing = faulty_3_df.isnull().sum()
print(faulty_3_df_missing)

faulty_4_df_missing = faulty_4_df.isnull().sum()
print(faulty_4_df_missing)

faulty_9_df_missing = faulty_9_df.isnull().sum()
print(faulty_9_df_missing)

faultfaulty_15_df_missing =faulty_15_df.isnull().sum()
print(faultfaulty_15_df_missing)


# DATA PRE-PROCESSING

# Label Encoding
from sklearn.preprocessing import LabelEncoder
le_df = combined_data_1.copy()
le = LabelEncoder()
le_df["Condition"] = le.fit_transform(le_df["Condition"])
print("Class Mapping:")
for i, class_name in enumerate(le.classes_):
    print(class_name, ":", i)

print(le_df.head().to_string())
print(le.classes_)


# Data Transformation
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

#Separating the data
x = le_df.drop("Condition" , axis = 1)
y = le_df["Condition"]
print(x.to_string() , x.shape)
print(y.to_string() , y.shape)

x_train , x_test , y_train , y_test = train_test_split(x , y , test_size = 0.2 , random_state = 42 , stratify = y)

scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

print(x_train_scaled.shape)
print(x_test_scaled.shape)
print(y_train.shape)
print(y_test.to_string())
print(y_test.shape)


# FEATURE SELECTION
# ANOVA F-TEST 
from sklearn.feature_selection import SelectKBest , f_classif
from sklearn.model_selection import train_test_split

x = le_df.drop("Condition" , axis = 1)
y = le_df["Condition"]
x_train , x_test , y_train , y_test = train_test_split(x , y , test_size = 0.2 , random_state = 42 , stratify = y)
selector = SelectKBest(score_func = f_classif , k = "all")
selector.fit(x_train , y_train)

selected_feature_names = x.columns[selector.get_support()]
f_scores = selector.scores_   # F-scores for each feature
p_values = selector.pvalues_  # P-values for each feature

anova_results = pd.DataFrame({"Feature": x_train.columns , "F_Score": f_scores , "P_Value": p_values})
anova_results = anova_results.sort_values(by="F_Score", ascending=False)
print(anova_results.head(10))

anova_results.to_csv("visualizations/anova_feature_ranking.csv", index=False)


# Variance Method
from sklearn.feature_selection import VarianceThreshold
selected = VarianceThreshold(threshold = 0.0)
selected.fit(x_train)
selected_feature_names_1 = x_train.columns[selected.get_support()]
print("Original number of features:", x_train.shape[1])
print("Selected number of features:", len(selected_feature_names_1))
print("Selected features:", selected_feature_names_1.tolist())


# WRAPPER METHODS
# RECURSIVE FEATURE ELIMINATION (RFE)
from sklearn.linear_model import LogisticRegression
from sklearn.feature_selection import RFE

model = LogisticRegression(max_iter = 2000)
rfe = RFE(estimator = model , n_features_to_select = 10 , step = 1)
rfe.fit(x_train_scaled , y_train)

selected_features_rfe = x_train.columns[rfe.support_]

print("Selected Features:")
print(selected_features_rfe.tolist())

print("\nFeature Rankings:")
rfe_results = pd.DataFrame({"Feature": x_train.columns , "Ranking": rfe.ranking_ , "Selected": rfe.support_})
print(rfe_results.sort_values("Ranking").to_string(index=False))
rfe_results.to_csv("visualizations/rfe_feature_ranking.csv" , index=False)


# EMBEDDED METHOD
# Tree-Based Methods
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators = 100 , random_state = 42 , n_jobs = -1)
rf.fit(x_train , y_train)
rf_importance = rf.feature_importances_
rf_results = pd.DataFrame({"Feature": x_train.columns , "Importance": rf_importance})
rf_results = rf_results.sort_values(by="Importance" , ascending=False)
print(rf_results.head(10).to_string(index = False))
rf_results.to_csv("visualizations/random_forest_feature_importance.csv" , index=False)


# FEATURE SUBSET CREATION
# So that we can give only the selected features to the classification models

X_train_all = x_train_scaled
X_test_all = x_test_scaled

anova_features = anova_results.head(10)["Feature"].tolist()
X_train_anova = x_train[anova_features]
X_test_anova = x_test[anova_features]

rfe_features = selected_features_rfe.tolist()
X_train_rfe = x_train[rfe_features]
X_test_rfe = x_test[rfe_features]

rf_features = rf_results.head(10)["Feature"].tolist()
X_train_rf = x_train[rf_features]
X_test_rf = x_test[rf_features]

print("All Features:", X_train_all.shape, X_test_all.shape)
print("ANOVA:", X_train_anova.shape, X_test_anova.shape)
print("RFE:", X_train_rfe.shape, X_test_rfe.shape)
print("Random Forest:", X_train_rf.shape, X_test_rf.shape)


# Scaling the feature subsets
from sklearn.preprocessing import StandardScaler
scaler_anova = StandardScaler()
X_train_anova_scaled = scaler_anova.fit_transform(X_train_anova)
X_test_anova_scaled = scaler_anova.transform(X_test_anova)
print(X_train_anova_scaled)
print(X_test_anova_scaled)

scaler_rfe = StandardScaler()
X_train_rfe_scaled = scaler_rfe.fit_transform(X_train_rfe)
X_test_rfe_scaled = scaler_rfe.transform(X_test_rfe)
print(X_train_rfe_scaled)
print(X_test_rfe_scaled)

scaler_rf = StandardScaler()
X_train_rf_scaled = scaler_rf.fit_transform(X_train_rf)
X_test_rf_scaled = scaler_rf.transform(X_test_rf)
print(X_train_rf_scaled)
print(X_test_rf_scaled)
print("ANOVA:", X_train_anova_scaled.shape, X_test_anova_scaled.shape)
print("RFE:", X_train_rfe_scaled.shape, X_test_rfe_scaled.shape)
print("Random Forest:", X_train_rf_scaled.shape, X_test_rf_scaled.shape)


# MODEL TRAINING
model_results = []

# Logistic Regression

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

modell = LogisticRegression(max_iter = 2000 , random_state = 42)
modell.fit(X_train_all , y_train)
y_pred = modell.predict(X_test_all)
print(y_pred)
print("Logistic Regression model trained successfully!")

accuracy = accuracy_score(y_test , y_pred)
precision = precision_score(y_test , y_pred , average = "weighted")
recall = recall_score(y_test , y_pred , average = "weighted")
f1_score_ = f1_score(y_test , y_pred , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_pred)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Logistic Regression" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# Decision Tree
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

dt = DecisionTreeClassifier(criterion = "entropy" , random_state = 0)
dt.fit(X_train_all , y_train)
y_predi = dt.predict(X_test_all)
print(y_predi)

accuracy = accuracy_score(y_test , y_predi)
precision = precision_score(y_test , y_predi , average = "weighted")
recall = recall_score(y_test , y_predi , average = "weighted")
f1_score_ = f1_score(y_test , y_predi , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predi)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Decision Tree" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# Random Forest
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

rfs = RandomForestClassifier(n_estimators = 100 , random_state = 42 , n_jobs = -1)
rfs.fit(X_train_all , y_train)
y_predict = rfs.predict(X_test_all)
print(y_predict)

accuracy = accuracy_score(y_test , y_predict)
precision = precision_score(y_test , y_predict , average = "weighted")
recall = recall_score(y_test , y_predict , average = "weighted")
f1_score_ = f1_score(y_test , y_predict , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predict)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Random Forest" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})

# SVM
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

svm = SVC(kernel = "linear")
svm.fit(X_train_all , y_train)
y_predictt = svm.predict(X_test_all)
print(y_predictt)

accuracy = accuracy_score(y_test , y_predictt)
precision = precision_score(y_test , y_predictt , average = "weighted")
recall = recall_score(y_test , y_predictt , average = "weighted")
f1_score_ = f1_score(y_test , y_predictt , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predictt)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "SVM" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# 1. MODEL COMPARISON GRAPH
model_comparison = pd.read_csv("visualizations/model_comparison.csv")

plt.figure(figsize=(9, 5))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.barplot(data = model_comparison , x = "Model" , y = "Accuracy" , palette = "dark")

plt.title("Model Accuracy Comparison" , fontweight = "bold" , fontsize = 15)
plt.xlabel("Machine Learning Models" , fontweight = "bold" , fontsize = 15)
plt.ylabel("Accuracy" , fontweight = "bold" , fontsize = 15)
plt.xticks()
plt.ylim(0, 1)
plt.tight_layout()

plt.savefig("visualizations/model_comparison.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Classification report
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import classification_report

rf = RandomForestClassifier(random_state=42 , n_jobs=-1)
param_grid = {"n_estimators": [100, 200, 300] , "max_depth": [5, 10, 15, None] , "min_samples_split": [2, 5, 10] , "min_samples_leaf": [1, 2, 4]}
grid_search = GridSearchCV(estimator=rf , param_grid=param_grid , cv=5 , scoring="accuracy" , n_jobs=-1 , verbose=2)
grid_search.fit(X_train_all, y_train)

print("Best Parameters:", grid_search.best_params_)
print("Best CV Accuracy:", grid_search.best_score_)
print("Best Model:", grid_search.best_estimator_)

best_rf = grid_search.best_estimator_

y_pred_best = best_rf.predict(X_test_all)

class_names = ["Normal" , "Fault-1" , "Fault-3" , "Fault-4" , "Fault-9" , "Fault-15"]
report = classification_report(y_test , y_pred , labels=[0, 1, 2, 3, 4, 5] , target_names=class_names , zero_division = 0)
print(report)

model_comparison = pd.DataFrame(model_results)
print(model_comparison.to_string(index=False))
model_comparison.to_csv("visualizations/model_comparison.csv", index=False)

cm = confusion_matrix(y_test, y_pred_best , labels=[0, 1, 2, 3, 4, 5])

cm_df = pd.DataFrame(cm , index = class_names , columns = class_names)

cm_df.to_csv("visualizations/best_model_confusion_matrix.csv")

plt.figure(figsize=(8, 6))
sns.heatmap(cm , annot=True , fmt="d" , cmap="Blues" , xticklabels=class_names , yticklabels=class_names)

plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.title("Confusion Matrix - Tuned Random Forest")
plt.tight_layout()

plt.savefig("visualizations/best_model_confusion_matrix.png", dpi=300)
plt.show()

=======
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

normal_test_data = np.loadtxt("dataset/d00_te.dat")
print(normal_test_data)

faulty_test_data = np.loadtxt("dataset/d01_te.dat")
print(faulty_test_data)

normal_data_shape = np.shape(normal_test_data)
print(normal_data_shape)

faulty_data_shape = np.shape(faulty_test_data)
print(faulty_data_shape)

np.info(normal_test_data)
np.info(faulty_test_data)

print(np.sum(normal_test_data))
print(np.mean(normal_test_data))
print(np.min(normal_test_data))
print(np.max(normal_test_data))
print(np.std(normal_test_data))
print(np.var(normal_test_data))

print(np.sum(faulty_test_data))
print(np.mean(faulty_test_data))
print(np.min(faulty_test_data))
print(np.max(faulty_test_data))
print(np.std(faulty_test_data))
print(np.var(faulty_test_data))

files = [
        "d00.dat" , "d00_te.dat",
        "d01.dat" , "d01_te.dat",
        "d03.dat" , "d03_te.dat",
        "d04.dat" , "d04_te.dat",
        "d09.dat" , "d09_te.dat",
        "d15.dat" , "d15_te.dat"
]

for file in files:
    data = np.loadtxt("dataset/" + file)
    print(file , data.shape)


# Load the normal dataset
normal_data = np.loadtxt("dataset/d00.dat")
print(normal_data.shape)
normal_data_transpose = normal_data.T
print(normal_data_transpose.shape)


# Load the faulty training datasets
faulty_1 = np.loadtxt("dataset/d01.dat")
faulty_3 = np.loadtxt("dataset/d03.dat")
faulty_4 = np.loadtxt("dataset/d04.dat")
faulty_9 = np.loadtxt("dataset/d09.dat")
faulty_15 = np.loadtxt("dataset/d15.dat")


# Converting into Pandas dataframe
# Assigning column names
column = [f"x{i}" for i in range(1,53)]

normal_df = pd.DataFrame(normal_data_transpose , columns = column)
faulty_1_df = pd.DataFrame(faulty_1 , columns = column)
faulty_3_df = pd.DataFrame(faulty_3 , columns = column)
faulty_4_df = pd.DataFrame(faulty_4 , columns = column)
faulty_9_df = pd.DataFrame(faulty_9 , columns = column)
faulty_15_df = pd.DataFrame(faulty_15 , columns = column)
"""
Why are we doing this?
- Each row represents one observation of the chemical process.
- Each column represents one process variable(We have 52 process variables)
- X1 through X52 are temporary column names. We'll use the official variable descriptions when we verify the dataset documentation.
"""

# EDA for all the datasets
# First for the training data

print("NORMAL TRAINING DATA")
print(normal_df.shape)
print(normal_df.head())
print(normal_df.info())
print(normal_df.describe())
print(normal_df.isnull().sum())
print(np.isnan(normal_data_transpose))
print(np.isinf(normal_data_transpose).sum())
print(normal_df.duplicated().sum())

print(normal_df.sum())
print(normal_df.mean())
print(normal_df.min())
print(normal_df.max())
print(normal_df.std())
print(normal_df.var())



print("FAULTY-1 TRAINING DATA")
print(faulty_1_df.shape)
print(faulty_1_df.head())
print(faulty_1_df.info())
print(faulty_1_df.describe())
print(faulty_1_df.isnull().sum())
print(np.isnan(faulty_1))
print(np.isinf(faulty_1).sum())
print(faulty_1_df.duplicated().sum())

print(faulty_1_df.sum())
print(faulty_1_df.mean())
print(faulty_1_df.min())
print(faulty_1_df.max())
print(faulty_1_df.std())
print(faulty_1_df.var())



print("FAULTY-3 TRAINING DATA")
print(faulty_3_df.shape)
print(faulty_3_df.head())
print(faulty_3_df.info())
print(faulty_3_df.describe())
print(faulty_3_df.isnull().sum())
print(np.isnan(faulty_3))
print(np.isinf(faulty_3).sum())
print(faulty_3_df.duplicated().sum())

print(faulty_3_df.sum())
print(faulty_3_df.mean())
print(faulty_3_df.min())
print(faulty_3_df.max())
print(faulty_3_df.std())
print(faulty_3_df.var())



print("FAULTY-4 TRAINING DATA")
print(faulty_4_df.shape)
print(faulty_4_df.head())
print(faulty_4_df.info())
print(faulty_4_df.describe())
print(faulty_4_df.isnull().sum())
print(np.isnan(faulty_4))
print(np.isinf(faulty_4).sum())
print(faulty_4_df.duplicated().sum())

print(faulty_4_df.sum())
print(faulty_4_df.mean())
print(faulty_4_df.min())
print(faulty_4_df.max())
print(faulty_4_df.std())
print(faulty_4_df.var())



print("FAULTY-9 TRAINING DATA")
print(faulty_9_df.shape)
print(faulty_9_df.head())
print(faulty_9_df.info())
print(faulty_9_df.describe())
print(faulty_9_df.isnull().sum())
print(np.isnan(faulty_9))
print(np.isinf(faulty_9).sum())
print(faulty_9_df.duplicated().sum())

print(faulty_9_df.sum())
print(faulty_9_df.mean())
print(faulty_9_df.min())
print(faulty_9_df.max())
print(faulty_9_df.std())
print(faulty_9_df.var())



print("FAULTY-15 TRAINING DATA")
print(faulty_15_df.shape)
print(faulty_15_df.head())
print(faulty_15_df.info())
print(faulty_15_df.describe())
print(faulty_15_df.isnull().sum())
print(np.isnan(faulty_15))
print(np.isinf(faulty_15).sum())
print(faulty_15_df.duplicated().sum())

print(faulty_15_df.sum())
print(faulty_15_df.mean())
print(faulty_15_df.min())
print(faulty_15_df.max())
print(faulty_15_df.std())
print(faulty_15_df.var())



a = normal_df["x1"]
b = faulty_1_df["x1"]
print(a)
print(b)

print(normal_df.head())
print(faulty_1_df.head())

faulty_1_df.columns = normal_df.columns
faulty_3_df.columns = normal_df.columns
faulty_4_df.columns = normal_df.columns
faulty_9_df.columns = normal_df.columns
faulty_15_df.columns = normal_df.columns
print(faulty_1_df)
print(faulty_1_df.head())
print(faulty_3_df.head())
print(faulty_4_df.head())
print(faulty_9_df.head())
print(faulty_15_df.head())

# Distribution Analysis using Plots
# Histograms --> normal v/s faulty-1
print(normal_df)
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_1_df , x = "x1" , color = "orange" , label = "Faulty-1" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 1" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-3
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_3_df , x = "x1" , color = "green" , label = "Faulty-3" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 3" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x3.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-4
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_4_df , x = "x1" , color = "yellow" , label = "Faulty-4" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 4" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x4.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-9
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_9_df , x = "x1" , color = "red" , label = "Faulty-9" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 9" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x9.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Histograms --> normal v/s faulty-15
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.histplot(data = normal_df , x = "x1" , color = "purple" , label = "Normal" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
sns.histplot(data = faulty_15_df , x = "x1" , color = "brown" , label = "Faulty-15" , palette = "deep" , bins = 20 , kde = True , alpha = 0.4 , stat="density")
plt.title("X1 Distribution: Normal vs Fault 15" , color = "purple" , fontsize = 15 , fontweight = "bold")
plt.legend()
sns.despine()
plt.savefig("visualizations/fault1_x15.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# BOX PLOTS --> Normal v/s faulty-1
merged_data = pd.concat([normal_df["x1"] , faulty_1_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-1"] * len(faulty_1_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 1" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault1_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()
"""
Interpretation of the graph
Parameter	                Observation
Median	          Fault-1 is significantly higher
IQR	              Fault-1 has greater variability
Outliers	         Present in both conditions
Distribution	Normal and Fault-1 are clearly separated

Important finding: X1 appears to be a useful feature for distinguishing Normal from Fault-1 operating conditions.
"""

merged_data = pd.concat([normal_df["x1"] , faulty_3_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-3"] * len(faulty_3_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 3" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault3_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_4_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-4"] * len(faulty_4_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 4" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault4_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_9_df["x1"]] , axis = 0)
print(merged_data.shape)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-9"] * len(faulty_9_df)})
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 9" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault9_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


merged_data = pd.concat([normal_df["x1"] , faulty_15_df["x1"]] , axis = 0)
print(merged_data.shape)
print(pd.DataFrame(merged_data))
print(merged_data)
print(normal_df)
print(faulty_1_df)
box_data = pd.DataFrame({"X1" : merged_data ,  
                         "Condition" : ["Normal"] * len(normal_df) + ["Fault-15"] * len(faulty_15_df)})
print(box_data)
plt.figure(figsize = (6,8))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = box_data , x = "Condition" , y = "X1" , palette = "dark")
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("X1 Distribution: Normal vs Fault 15" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/box_fault15_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# HEATMAP FOR NORMAL DATA
column = [f"x{i}" for i in range(1,53)]
a = normal_df[column].corr()
plt.figure(figsize = (14,12))
sns.heatmap(data = normal_df[column].corr() , cmap = "coolwarm" , vmin = -1 , vmax = 1 , linewidths = 1 , linecolor = "black")
plt.title("Correlation Heatmap - Normal Data" , fontsize = 25 , fontweight = "bold")
plt.tight_layout()
plt.savefig("visualizations/heatmap.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# HEATMAP FOR FAULT-1 DATA
column = [f"x{i}" for i in range(1,53)]
a = faulty_1_df[column].corr()
plt.figure(figsize = (14,12))
sns.heatmap(data = faulty_1_df[column].corr() , cmap = "coolwarm" , vmin = -1 , vmax = 1 , linewidths = 1 , linecolor = "black")
plt.title("Correlation Heatmap - Faulty-1 Data" , fontsize = 25 , fontweight = "bold")
plt.tight_layout()
plt.savefig("visualizations/heatmap_faulty_1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR NORMAL DATA
print(normal_df)
sns.set_context("notebook")
sns.set_style("darkgrid")
sns.pairplot(data = normal_df[["x1" , "x2" , "x3" , "x4"]] , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_normal.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data = normal_df[["x1" , "x2" , "x3" , "x4"]] , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_normal.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR FAULT-1 DATA
sns.set_context("notebook")
sns.set_style("darkgrid")
sns.pairplot(data = faulty_1_df[["x1" , "x2" , "x3" , "x4"]] , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data = faulty_1_df[["x1" , "x2" , "x3" , "x4"]] , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# PAIR PLOT FOR NORMAL VS FAULT-1
sns.set_context("notebook")
sns.set_style("darkgrid")
combined_data = pd.concat([normal_df.assign(Condition="Normal"),
                           faulty_1_df.assign(Condition="Fault-1")], 
                           ignore_index = True)
sns.pairplot(data = combined_data , vars=["x1", "x2", "x3", "x4"] , hue = "Condition" , diag_kind = "kde" , kind = "scatter" , palette = "Set1")
plt.savefig("visualizations/pairplot_normal_vs_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()

graph = sns.PairGrid(data=combined_data[["x1", "x2", "x3", "x4", "Condition"]] , hue = "Condition" , palette = "Set1")
graph.map_upper(sns.scatterplot)
graph.map_lower(sns.kdeplot)
graph.map_diag(sns.histplot)
graph.add_legend()
plt.savefig("visualizations/pairgrid_normal_vs_fault1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# FEATURE-WISE COMPARISON
combined_data_1 = pd.concat([normal_df.assign(Condition="Normal"),
                           faulty_1_df.assign(Condition="Fault-1"), 
                           faulty_3_df.assign(Condition="Fault-3"), 
                           faulty_4_df.assign(Condition="Fault-4"), 
                           faulty_9_df.assign(Condition="Fault-9"), 
                           faulty_15_df.assign(Condition="Fault-15")], 
                           ignore_index = True)
print(combined_data_1.shape)
print(combined_data_1.to_string())
plt.figure(figsize = (10,7))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.boxplot(data = combined_data_1 , x = "Condition" , y = "x1" , hue = "Condition" , palette = "dark" ,legend = False)
plt.xlabel("Operating Condition" , fontweight = "bold" , fontsize = 15)
plt.ylabel("X1" , fontweight = "bold" , fontsize = 15)
plt.title("Feature-wise Comparison: X1 across Normal and Fault Conditions" , fontweight = "bold" , fontsize = 15)
plt.savefig("visualizations/feature_comparison_x1.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# FEATURE-WISE COMPARISON FOR ALL 52 FEATURES

features = [f"x{i}" for i in range(1, 53)]

for feature in features:

    plt.figure(figsize=(10, 7))
    sns.set_style("darkgrid")
    sns.set_context("notebook")

    sns.boxplot(data=combined_data_1 , x="Condition" , y=feature , hue="Condition" , palette="Set1" , legend=False)

    plt.xlabel("Operating Condition", fontsize=13, fontweight="bold")
    plt.ylabel(feature.upper(), fontsize=13, fontweight="bold")

    plt.title(f"Feature-wise Comparison: {feature.upper()} across Normal and Fault Conditions" , fontsize=14 , fontweight="bold")

    plt.tight_layout()
    plt.savefig(f"visualizations/feature_comparison_{feature}.png" , dpi=300 , bbox_inches="tight")

    plt.show()
    plt.close()



# SUMMARY STATISTICS FOR ALL 52 FEATURES
features = [f"x{i}" for i in range(1, 53)]

summary_stats = combined_data_1.groupby("Condition", sort=False)[features].agg(["count", "mean", "median", "std", "min", "max" , "var"])

print(summary_stats)
summary_stats.to_csv("visualizations/feature_summary_statistics.csv")

print("Summary statistics saved successfully!")
print(summary_stats.T)



# FEATURE IDENTIFICATION AND RANKING
features = [f"x{i}" for i in range(1, 53)]

mean_values = combined_data_1.groupby("Condition")[features].mean()
normal_means = mean_values.loc["Normal"]

faults = ["Fault-1", "Fault-3", "Fault-4", "Fault-9", "Fault-15"]

percentage_change = pd.DataFrame(index=features)

for fault in faults:
    percentage_change[fault] = ((mean_values.loc[fault] - normal_means)/ normal_means.abs().replace(0, np.nan)) * 100

# Calculate absolute percentage change for ranking
percentage_change["Average_Change"] = (percentage_change[faults].abs().mean(axis=1))

percentage_change["Maximum_Change"] = (percentage_change[faults].abs().max(axis=1))
ranked_features = percentage_change.sort_values(by="Average_Change" , ascending=False)

print("TOP 15 MOST DISCRIMINATING FEATURES")
print(ranked_features.head(15))

ranked_features.to_csv("visualizations/feature_ranking.csv")
print(ranked_features.head(15).to_string())
print("Feature ranking saved successfully!")



# INDIVIDUAL FAULT-WISE FEATURE RANKING
fault_rankings = {}
for fault in faults:
    change = ((mean_values.loc[fault] - normal_means)/ normal_means.abs().replace(0, np.nan)) * 100

    ranking = pd.DataFrame({"Percentage_Change": change , "Absolute_Change": change.abs()})

    ranking = ranking.sort_values(by="Absolute_Change" , ascending=False)
    fault_rankings[fault] = ranking

    print("\n" + "=" * 45)
    print(f"TOP 5 FEATURES FOR {fault}")
    print("=" * 45)

    print(fault_rankings[fault].head(5).to_string())


# COMBINE ALL FAULT RANKINGS INTO ONE DATAFRAME

all_rankings = []

for fault, ranking in fault_rankings.items():

    temp = ranking.copy()
    temp.index.name = "Feature"
    temp = temp.reset_index()

    temp.insert(0, "Fault", fault)

    temp["Rank"] = range(1, len(temp) + 1)

    all_rankings.append(temp)

final_rankings = pd.concat(all_rankings , ignore_index=True)

final_rankings.to_csv("visualizations/individual_fault_rankings.csv" , index=False)

print("\nAll individual fault rankings saved successfully!")


# Data Preprocessing
# Missing value handling and Removing the missing values

normal_df_missing = normal_df.isnull().sum()
print(normal_df_missing)

faulty_1_df_missing = faulty_1_df.isnull().sum()
print(faulty_1_df_missing)

faulty_3_df_missing = faulty_3_df.isnull().sum()
print(faulty_3_df_missing)

faulty_4_df_missing = faulty_4_df.isnull().sum()
print(faulty_4_df_missing)

faulty_9_df_missing = faulty_9_df.isnull().sum()
print(faulty_9_df_missing)

faultfaulty_15_df_missing =faulty_15_df.isnull().sum()
print(faultfaulty_15_df_missing)


# DATA PRE-PROCESSING

# Label Encoding
from sklearn.preprocessing import LabelEncoder
le_df = combined_data_1.copy()
le = LabelEncoder()
le_df["Condition"] = le.fit_transform(le_df["Condition"])
print("Class Mapping:")
for i, class_name in enumerate(le.classes_):
    print(class_name, ":", i)

print(le_df.head().to_string())
print(le.classes_)


# Data Transformation
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

#Separating the data
x = le_df.drop("Condition" , axis = 1)
y = le_df["Condition"]
print(x.to_string() , x.shape)
print(y.to_string() , y.shape)

x_train , x_test , y_train , y_test = train_test_split(x , y , test_size = 0.2 , random_state = 42 , stratify = y)

scaler = StandardScaler()
x_train_scaled = scaler.fit_transform(x_train)
x_test_scaled = scaler.transform(x_test)

print(x_train_scaled.shape)
print(x_test_scaled.shape)
print(y_train.shape)
print(y_test.to_string())
print(y_test.shape)


# FEATURE SELECTION
# ANOVA F-TEST 
from sklearn.feature_selection import SelectKBest , f_classif
from sklearn.model_selection import train_test_split

x = le_df.drop("Condition" , axis = 1)
y = le_df["Condition"]
x_train , x_test , y_train , y_test = train_test_split(x , y , test_size = 0.2 , random_state = 42 , stratify = y)
selector = SelectKBest(score_func = f_classif , k = "all")
selector.fit(x_train , y_train)

selected_feature_names = x.columns[selector.get_support()]
f_scores = selector.scores_   # F-scores for each feature
p_values = selector.pvalues_  # P-values for each feature

anova_results = pd.DataFrame({"Feature": x_train.columns , "F_Score": f_scores , "P_Value": p_values})
anova_results = anova_results.sort_values(by="F_Score", ascending=False)
print(anova_results.head(10))

anova_results.to_csv("visualizations/anova_feature_ranking.csv", index=False)


# Variance Method
from sklearn.feature_selection import VarianceThreshold
selected = VarianceThreshold(threshold = 0.0)
selected.fit(x_train)
selected_feature_names_1 = x_train.columns[selected.get_support()]
print("Original number of features:", x_train.shape[1])
print("Selected number of features:", len(selected_feature_names_1))
print("Selected features:", selected_feature_names_1.tolist())


# WRAPPER METHODS
# RECURSIVE FEATURE ELIMINATION (RFE)
from sklearn.linear_model import LogisticRegression
from sklearn.feature_selection import RFE

model = LogisticRegression(max_iter = 2000)
rfe = RFE(estimator = model , n_features_to_select = 10 , step = 1)
rfe.fit(x_train_scaled , y_train)

selected_features_rfe = x_train.columns[rfe.support_]

print("Selected Features:")
print(selected_features_rfe.tolist())

print("\nFeature Rankings:")
rfe_results = pd.DataFrame({"Feature": x_train.columns , "Ranking": rfe.ranking_ , "Selected": rfe.support_})
print(rfe_results.sort_values("Ranking").to_string(index=False))
rfe_results.to_csv("visualizations/rfe_feature_ranking.csv" , index=False)


# EMBEDDED METHOD
# Tree-Based Methods
from sklearn.ensemble import RandomForestClassifier
rf = RandomForestClassifier(n_estimators = 100 , random_state = 42 , n_jobs = -1)
rf.fit(x_train , y_train)
rf_importance = rf.feature_importances_
rf_results = pd.DataFrame({"Feature": x_train.columns , "Importance": rf_importance})
rf_results = rf_results.sort_values(by="Importance" , ascending=False)
print(rf_results.head(10).to_string(index = False))
rf_results.to_csv("visualizations/random_forest_feature_importance.csv" , index=False)


# FEATURE SUBSET CREATION
# So that we can give only the selected features to the classification models

X_train_all = x_train_scaled
X_test_all = x_test_scaled

anova_features = anova_results.head(10)["Feature"].tolist()
X_train_anova = x_train[anova_features]
X_test_anova = x_test[anova_features]

rfe_features = selected_features_rfe.tolist()
X_train_rfe = x_train[rfe_features]
X_test_rfe = x_test[rfe_features]

rf_features = rf_results.head(10)["Feature"].tolist()
X_train_rf = x_train[rf_features]
X_test_rf = x_test[rf_features]

print("All Features:", X_train_all.shape, X_test_all.shape)
print("ANOVA:", X_train_anova.shape, X_test_anova.shape)
print("RFE:", X_train_rfe.shape, X_test_rfe.shape)
print("Random Forest:", X_train_rf.shape, X_test_rf.shape)


# Scaling the feature subsets
from sklearn.preprocessing import StandardScaler
scaler_anova = StandardScaler()
X_train_anova_scaled = scaler_anova.fit_transform(X_train_anova)
X_test_anova_scaled = scaler_anova.transform(X_test_anova)
print(X_train_anova_scaled)
print(X_test_anova_scaled)

scaler_rfe = StandardScaler()
X_train_rfe_scaled = scaler_rfe.fit_transform(X_train_rfe)
X_test_rfe_scaled = scaler_rfe.transform(X_test_rfe)
print(X_train_rfe_scaled)
print(X_test_rfe_scaled)

scaler_rf = StandardScaler()
X_train_rf_scaled = scaler_rf.fit_transform(X_train_rf)
X_test_rf_scaled = scaler_rf.transform(X_test_rf)
print(X_train_rf_scaled)
print(X_test_rf_scaled)
print("ANOVA:", X_train_anova_scaled.shape, X_test_anova_scaled.shape)
print("RFE:", X_train_rfe_scaled.shape, X_test_rfe_scaled.shape)
print("Random Forest:", X_train_rf_scaled.shape, X_test_rf_scaled.shape)


# MODEL TRAINING
model_results = []

# Logistic Regression

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

modell = LogisticRegression(max_iter = 2000 , random_state = 42)
modell.fit(X_train_all , y_train)
y_pred = modell.predict(X_test_all)
print(y_pred)
print("Logistic Regression model trained successfully!")

accuracy = accuracy_score(y_test , y_pred)
precision = precision_score(y_test , y_pred , average = "weighted")
recall = recall_score(y_test , y_pred , average = "weighted")
f1_score_ = f1_score(y_test , y_pred , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_pred)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Logistic Regression" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# Decision Tree
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

dt = DecisionTreeClassifier(criterion = "entropy" , random_state = 0)
dt.fit(X_train_all , y_train)
y_predi = dt.predict(X_test_all)
print(y_predi)

accuracy = accuracy_score(y_test , y_predi)
precision = precision_score(y_test , y_predi , average = "weighted")
recall = recall_score(y_test , y_predi , average = "weighted")
f1_score_ = f1_score(y_test , y_predi , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predi)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Decision Tree" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# Random Forest
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

rfs = RandomForestClassifier(n_estimators = 100 , random_state = 42 , n_jobs = -1)
rfs.fit(X_train_all , y_train)
y_predict = rfs.predict(X_test_all)
print(y_predict)

accuracy = accuracy_score(y_test , y_predict)
precision = precision_score(y_test , y_predict , average = "weighted")
recall = recall_score(y_test , y_predict , average = "weighted")
f1_score_ = f1_score(y_test , y_predict , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predict)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "Random Forest" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})

# SVM
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score , precision_score , recall_score , confusion_matrix , f1_score

svm = SVC(kernel = "linear")
svm.fit(X_train_all , y_train)
y_predictt = svm.predict(X_test_all)
print(y_predictt)

accuracy = accuracy_score(y_test , y_predictt)
precision = precision_score(y_test , y_predictt , average = "weighted")
recall = recall_score(y_test , y_predictt , average = "weighted")
f1_score_ = f1_score(y_test , y_predictt , average = "weighted")
confusion_matrix_ = confusion_matrix(y_test , y_predictt)
print(accuracy)
print(precision)
print(recall)
print(f1_score_)
print(confusion_matrix_)

model_results.append({"Model": "SVM" , "Accuracy": accuracy , "Precision": precision , "Recall": recall , "F1-Score": f1_score_})


# 1. MODEL COMPARISON GRAPH
model_comparison = pd.read_csv("visualizations/model_comparison.csv")

plt.figure(figsize=(9, 5))
sns.set_style("darkgrid")
sns.set_context("notebook")
sns.barplot(data = model_comparison , x = "Model" , y = "Accuracy" , palette = "dark")

plt.title("Model Accuracy Comparison" , fontweight = "bold" , fontsize = 15)
plt.xlabel("Machine Learning Models" , fontweight = "bold" , fontsize = 15)
plt.ylabel("Accuracy" , fontweight = "bold" , fontsize = 15)
plt.xticks()
plt.ylim(0, 1)
plt.tight_layout()

plt.savefig("visualizations/model_comparison.png" , dpi = 300 , bbox_inches = "tight")
plt.show()


# Classification report
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import classification_report

rf = RandomForestClassifier(random_state=42 , n_jobs=-1)
param_grid = {"n_estimators": [100, 200, 300] , "max_depth": [5, 10, 15, None] , "min_samples_split": [2, 5, 10] , "min_samples_leaf": [1, 2, 4]}
grid_search = GridSearchCV(estimator=rf , param_grid=param_grid , cv=5 , scoring="accuracy" , n_jobs=-1 , verbose=2)
grid_search.fit(X_train_all, y_train)

print("Best Parameters:", grid_search.best_params_)
print("Best CV Accuracy:", grid_search.best_score_)
print("Best Model:", grid_search.best_estimator_)

best_rf = grid_search.best_estimator_

y_pred_best = best_rf.predict(X_test_all)

class_names = ["Normal" , "Fault-1" , "Fault-3" , "Fault-4" , "Fault-9" , "Fault-15"]
report = classification_report(y_test , y_pred , labels=[0, 1, 2, 3, 4, 5] , target_names=class_names , zero_division = 0)
print(report)

model_comparison = pd.DataFrame(model_results)
print(model_comparison.to_string(index=False))
model_comparison.to_csv("visualizations/model_comparison.csv", index=False)

cm = confusion_matrix(y_test, y_pred_best , labels=[0, 1, 2, 3, 4, 5])

cm_df = pd.DataFrame(cm , index = class_names , columns = class_names)

cm_df.to_csv("visualizations/best_model_confusion_matrix.csv")

plt.figure(figsize=(8, 6))
sns.heatmap(cm , annot=True , fmt="d" , cmap="Blues" , xticklabels=class_names , yticklabels=class_names)

plt.xlabel("Predicted Class")
plt.ylabel("Actual Class")
plt.title("Confusion Matrix - Tuned Random Forest")
plt.tight_layout()

plt.savefig("visualizations/best_model_confusion_matrix.png", dpi=300)
plt.show()

>>>>>>> 5967a9ea069c1053c5caa23b322f8cf515c088c5
print("Best model report and confusion matrix saved successfully!")