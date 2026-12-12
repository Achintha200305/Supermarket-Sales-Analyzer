import streamlit as st


from Analyzer import DataManager
from DistributionAnalyzer import DistributionAnalyzer
from ChartGenerator import ChartGenerator

st.set_page_config(page_title="Supermarket Sales Analyzer",layout="wide")
st.title("Supermarket Sales Analyzer")
st.image("914333004_122123449215500403_1296070778075426898_n.jpg")
file_path="Supermarket Sales.csv"
dm = DataManager(file_path)
dm.clean_data()

st.sidebar.header("Filter Options")
selected_branch=st.sidebar.selectbox("Select Branch",dm.get_branches())
selected_product=st.sidebar.selectbox("Select Product Line",dm.get_product_lines())
selected_column=st.sidebar.selectbox("Select Metric to Analyze",["Total","Unit price","Quantity","Rating"])

filtered_df=dm.filter_data(selected_branch,selected_product)

Analyzer = DistributionAnalyzer(filtered_df)
stats=Analyzer.get_summary_stats(selected_column)
outliers=Analyzer.detect_outliers(selected_column)

st.subheader(f"Summary Statistics for {selected_column}")
col1, col2, col3, col4,col5 = st.columns(5)
col1.metric("Mean",f"{stats['Mean']:.2f}")
col2.metric("Median",f"{stats['Median']:.2f}")
col3.metric("StdDev",f"{stats['StdDev']:.2f}")
col4.metric("Skewness",f"{stats['skewness']:.2f}")
col5.metric("Outliers Found",len(outliers))

st.divider()

st.subheader("Distribution & Outlier Visualization")
chart_generator=ChartGenerator(filtered_df)
fig=chart_generator.plot_distribution(selected_column)
st.pyplot(fig)

st.subheader("Detected Anomalies / Outliers")
if len(outliers)>0:
    st.dataframe(outliers)
else:
    st.subheader("No Outliers Found")