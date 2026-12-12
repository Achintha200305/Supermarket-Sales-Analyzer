import pandas as pd

class DataManager:
    def __init__(self,file_path):
        self.df=pd.read_csv(file_path)

    def clean_data(self):
        self.df.dropna(inplace=True)
        self.df.drop_duplicates(inplace=True)
        self.df.columns=self.df.columns.str.strip()
        if 'Sales' in self.df.columns and 'Total' not in self.df.columns:
            self.df.rename(columns={'Sales':'Total'}, inplace=True)
        return self.df

    def get_branches(self):
        return["All"]+list(self.df["Branch"].unique())

    def get_product_lines(self):
        return["All"]+list(self.df["Product line"].unique())

    def filter_data(self,branches,product_lines):
        filtered_df=self.df.copy()

        if branches !="All":
            filtered_df=filtered_df[filtered_df["Branch"]==branches]

        if product_lines !="All":
            filtered_df=filtered_df[filtered_df["Product line"]==product_lines]

        return filtered_df






