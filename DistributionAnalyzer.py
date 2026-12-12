class DistributionAnalyzer:
    def __init__(self,df):
        self.df = df

    def get_summary_stats(self,column):
        return {
            "Mean" : self.df[column].mean(),
            "Median" : self.df[column].median(),
            "StdDev" : self.df[column].std(),
            "skewness" : self.df[column].skew(),
        }
    def detect_outliers(self,column):
        Q1=self.df[column].quantile(0.25)
        Q3=self.df[column].quantile(0.75)
        IQR=Q3-Q1
        lower_bound=Q1-1.5*IQR
        upper_bound=Q3+1.5*IQR
        outliers=self.df[(self.df[column]<lower_bound)|(self.df[column]>upper_bound)].copy()
        return outliers


