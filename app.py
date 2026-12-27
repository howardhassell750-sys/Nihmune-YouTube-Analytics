import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
st.set_page_config(page_title='Numi Intelligence',layout='wide')
st.title('NUMI | Creator Intelligence')
st.caption('Independent portfolio project • Public YouTube data')
import os
import collect

@st.cache_data(ttl=21600, show_spinner=False)
def load_youtube_data():
    if os.getenv("YOUTUBE_API_KEY"):
        try:
            collect.main()
        except Exception:
            return None

    if Path("data/videos.csv").exists():
        return pd.read_csv("data/videos.csv")

    return None

with st.spinner("Loading Nihmune YouTube analytics..."):
    df = load_youtube_data()

if df is None:
    st.error(
        "Unable to load YouTube data. Check API configuration."
    )
    st.stop()

st.success("YouTube analytics data loaded successfully!")
for col in ['views','likes','comments']: df[col]=pd.to_numeric(df[col],errors='coerce')
df['published_at']=pd.to_datetime(df['published_at'],utc=True)
channels=st.multiselect('Channels',df.channel.unique(),default=list(df.channel.unique()))
df=df[df.channel.isin(channels)].copy()
if df.empty: st.stop()
a,b,c=st.columns(3)
a.metric('Collected videos',len(df)); b.metric('Lifetime views on collected videos',f'{df.views.sum():,.0f}'); c.metric('Median views',f'{df.views.median():,.0f}')
st.plotly_chart(px.bar(df.nlargest(15,'views').sort_values('views'),x='views',y='title',color='channel',orientation='h',title='Top 15 videos by lifetime views'),use_container_width=True)
df['month']=df.published_at.dt.strftime('%Y-%m')
m=df.groupby(['month','channel'],as_index=False).agg(uploads=('video_id','count'),median_views=('views','median'))
st.plotly_chart(px.line(m,x='month',y='uploads',color='channel',title='Monthly upload counts'),use_container_width=True)
st.plotly_chart(px.line(m,x='month',y='median_views',color='channel',title='Median lifetime views by publication month'),use_container_width=True)
st.caption('Older videos have had more time to accumulate views. Publication cohorts are not historical monthly view totals.')
df['engagement_pct']=100*(df.likes+df.comments)/df.views.where(df.views>0)
st.dataframe(df[['channel','title','views','likes','comments','engagement_pct']],use_container_width=True)
if Path('data/channel_history.csv').exists():
    h=pd.read_csv('data/channel_history.csv'); h=h[h.channel.isin(channels)]
    st.plotly_chart(px.line(h,x='collected_at',y='subscribers',color='channel',markers=True,title='Subscriber snapshots'),use_container_width=True)
