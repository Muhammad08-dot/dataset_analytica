import os
import sys
import pandas as pd
from data_manager import DataManager
from visualization import create_hist_plot, create_scatter_plot, create_correlation_heatmap
import matplotlib.pyplot as plt

def main_menu():
    handler = DataManager()
    
    while True:
        print("\n" + "="*50)
        print("      DATASET ANALYTICA - TERMINAL DASHBOARD")
        print("="*50)
        print("1. Launch Web Dashboard (Streamlit UI)")
        print("2. Search & Download Dataset (Kaggle)")
        print("3. Clean a Local Dataset")
        print("4. Generate Visualizations (Local CSV)")
        print("5. Exit")
        print("="*50)
        
        choice = input("Select an option (1-5): ")
        
        if choice == '1':
            print("\nLaunching Web Dashboard...")
            # This runs the streamlit app and blocks until you stop it
            os.system(f"{sys.executable} -m streamlit run dashboard.py")
            
        elif choice == '2':
            query = input("\nEnter search topic (e.g., Iris): ")
            try:
                print("Searching...")
                options = handler.search_kaggle(query)
                if not options:
                    print("No datasets found.")
                    continue
                    
                print("\nFound Datasets:")
                keys = list(options.keys())
                for i, key in enumerate(keys):
                    print(f"{i+1}. {key}")
                    
                sel = input("\nSelect dataset to download (number) or press Enter to cancel: ")
                if not sel.strip():
                    continue
                    
                sel = int(sel) - 1
                if 0 <= sel < len(keys):
                    print("Downloading...")
                    df = handler.download_dataset(options[keys[sel]])
                    if df is not None:
                        print(f"Success! Loaded dataset with {df.shape[0]} rows and {df.shape[1]} columns.")
                        out_name = "downloaded_dataset.csv"
                        df.to_csv(out_name, index=False)
                        print(f"Saved as '{out_name}' in the current folder.")
                else:
                    print("Invalid selection.")
            except Exception as e:
                print(f"Error: {e}")
                
        elif choice == '3':
            file_name = input("\nEnter CSV filename to clean (e.g., downloaded_dataset.csv): ")
            if os.path.exists(file_name):
                try:
                    df = pd.read_csv(file_name)
                    print(f"Original shape: {df.shape}")
                    df = handler.clean_data(df)
                    out_name = "cleaned_" + file_name
                    df.to_csv(out_name, index=False)
                    print(f"✨ Data cleaned! Missing values imputed.")
                    print(f"Saved to {out_name}")
                except Exception as e:
                    print(f"Error processing file: {e}")
            else:
                print("File not found.")
                
        elif choice == '4':
            file_name = input("\nEnter CSV filename to visualize: ")
            if os.path.exists(file_name):
                try:
                    df = pd.read_csv(file_name)
                    print("\n1. Histogram\n2. Scatter Plot\n3. Correlation Heatmap")
                    v_choice = input("Select plot type (1-3): ")
                    
                    num_cols = df.select_dtypes(include=['number']).columns.tolist()
                    
                    if v_choice == '1':
                        if num_cols:
                            print(f"\nAvailable Numeric columns: {', '.join(num_cols)}")
                            col = input("Enter column name exactly as above: ")
                            if col in num_cols:
                                fig = create_hist_plot(df, col)
                                plt.show()
                            else:
                                print("Invalid column name.")
                        else:
                            print("No numeric columns available.")
                    
                    elif v_choice == '2':
                        if len(num_cols) >= 2:
                            print(f"\nAvailable Numeric columns: {', '.join(num_cols)}")
                            col_x = input("Enter X-axis column name: ")
                            col_y = input("Enter Y-axis column name: ")
                            if col_x in num_cols and col_y in num_cols:
                                fig = create_scatter_plot(df, col_x, col_y)
                                plt.show()
                            else:
                                print("Invalid column names.")
                        else:
                            print("Need at least 2 numeric columns for a scatter plot.")
                    
                    elif v_choice == '3':
                        if len(num_cols) >= 2:
                            fig = create_correlation_heatmap(df)
                            plt.show()
                        else:
                            print("Need at least 2 numeric columns for a heatmap.")
                    else:
                        print("Invalid plot choice.")
                except Exception as e:
                    print(f"Error reading or plotting data: {e}")
            else:
                print("File not found.")
                
        elif choice == '5':
            print("Exiting Dataset Analytica Terminal Dashboard. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main_menu()
