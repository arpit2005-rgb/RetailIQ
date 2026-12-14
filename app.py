import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine, text
from pipeline import transform, load

st.set_page_config(page_title='RetailIQ',page_icon='📊',layout='wide')
st.title('RetailIQ | Retail Sales Analytics')
st.caption('Extract → Transform → Load → Analyze')
upload=st.sidebar.file_uploader('Upload retail CSV',type='csv')
try:
    raw=pd.read_csv(upload if upload is not None else 'data/sample.csv',encoding_errors='replace')
    df=transform(raw)
except Exception as e:
    st.error(str(e)); st.stop()
st.sidebar.caption('Uploaded data' if upload is not None else 'Synthetic demonstration data')
st.sidebar.metric('Rows removed during cleaning',len(raw)-len(df))
if df.empty:
    st.warning('No valid rows'); st.stop()
regions=st.sidebar.multiselect('Region',sorted(df.region.unique()),default=sorted(df.region.unique()))
categories=st.sidebar.multiselect('Category',sorted(df.category.unique()),default=sorted(df.category.unique()))
f=df[df.region.isin(regions)&df.category.isin(categories)]
a,b,c,d=st.columns(4)
a.metric('Revenue',f'{f.sales.sum():,.2f}'); b.metric('Profit',f'{f.profit.sum():,.2f}'); c.metric('Records',len(f)); d.metric('Profit margin',f'{100*f.profit.sum()/f.sales.sum():.1f}%' if f.sales.sum() else 'N/A')
if f.empty:
    st.info('Select at least one region and category.'); st.stop()
a,b=st.columns(2)
with a:
    st.subheader('Monthly revenue'); st.line_chart(f.groupby('month').sales.sum())
with b:
    st.subheader('Revenue by category'); st.bar_chart(f.groupby('category').sales.sum())
a,b=st.columns(2)
with a:
    st.subheader('Regional profitability'); st.bar_chart(f.groupby('region').profit.sum())
with b:
    st.subheader('Sales distribution'); fig,ax=plt.subplots(); sns.histplot(data=f,x='sales',ax=ax); st.pyplot(fig); plt.close(fig)
st.subheader('SQL analytics: category ranking')
engine=load(f,'sqlite:///:memory:')
query='''WITH totals AS (SELECT category, SUM(sales) AS revenue, SUM(profit) AS profit FROM sales GROUP BY category) SELECT category, ROUND(revenue,2) AS revenue, ROUND(profit,2) AS profit, DENSE_RANK() OVER (ORDER BY revenue DESC) AS revenue_rank FROM totals ORDER BY revenue_rank'''
with engine.connect() as conn:
    st.dataframe(pd.read_sql(text(query),conn),use_container_width=True)
engine.dispose()
with st.expander('View SQL query'): st.code(query,language='sql')
st.subheader('Cleaned records'); st.dataframe(f,use_container_width=True)
st.download_button('Download cleaned CSV',f.to_csv(index=False),'cleaned_sales.csv','text/csv')
