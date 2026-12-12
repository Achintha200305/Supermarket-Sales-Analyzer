import matplotlib.pyplot as plt

class ChartGenerator:
    def __init__(self,df):
        self.df=df

    def plot_distribution(self,column):
        fig,(ax_boxplot,ax_hist) = plt.subplots(2,1,
        figsize=(20,10),
                                                gridspec_kw={"height_ratios":[0.25,0.75]}
                                                )
        ax_boxplot.boxplot(self.df[column],vert=False)
        ax_boxplot.set_title("Distribution of "+column)
        ax_boxplot.set_yticks([])

        ax_hist.hist(self.df[column],bins=50,color="blue")
        ax_hist.set_title("Histogram of "+column)
        ax_hist.set_xlabel("Number of "+column)
        ax_hist.set_ylabel("Frequency")

        plt.tight_layout()
        return fig
