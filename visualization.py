import matplotlib.pyplot as plt
import seaborn as sns

def create_hist_plot(df, column):
    """Selected column ka histogram banata hai."""
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(df[column], kde=True, ax=ax, color='skyblue')
    plt.title(f'Histogram of {column}')
    plt.tight_layout()
    return fig

def create_scatter_plot(df, col_x, col_y):
    """Do columns ke darmiyan scatter plot banata hai."""
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=df, x=col_x, y=col_y, ax=ax, color='coral')
    plt.title(f'Scatter Plot: {col_x} vs {col_y}')
    plt.tight_layout()
    return fig

def create_correlation_heatmap(df):
    """Numeric columns ka correlation heatmap banata hai."""
    fig, ax = plt.subplots(figsize=(8, 6))
    num_df = df.select_dtypes(include=['number'])
    if not num_df.empty:
        sns.heatmap(num_df.corr(), annot=True, cmap='coolwarm', fmt=".2f", ax=ax)
        plt.title('Correlation Heatmap')
    plt.tight_layout()
    return fig
