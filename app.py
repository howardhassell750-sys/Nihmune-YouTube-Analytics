import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
st.set_page_config(page_title='Numi Intelligence',layout='wide')
st.title('NUMI | Creator Intelligence')
st.caption('Independent portfolio project • Public YouTube data')
import os
import collect
import requests

try:
    api_key = st.secrets["YOUTUBE_API_KEY"].strip()
except (KeyError, FileNotFoundError):
    api_key = os.getenv("YOUTUBE_API_KEY", "").strip()

if not api_key:
    st.error("API key missing from Streamlit Secrets.")
    st.stop()

os.environ["YOUTUBE_API_KEY"] = api_key

@st.cache_data(ttl=21600, show_spinner=False)
def load_youtube_data():
    collect.main()
    return pd.read_csv("data/videos.csv")

try:
    with st.spinner("Loading YouTube analytics..."):
        df = load_youtube_data()

except requests.exceptions.HTTPError as error:
    status = error.response.status_code

        
       

    
    try: 
        details = error.response.json()["error"]
        reason = details["errors"][0]["reason"]
        if details.get("details"):
            reason = details["details"][0].get("reason", reason)
    except (ValueError, KeyError, IndexError, TypeError):
        reason = "Unknown"

    safe_reasons = {
        "keyInvalid", "API_KEY_INVALID",
        "API_KEY_EXPIRED", "invalidPageToken",
        "invalidParameter", "badRequest",
        "quotaExceeded", "accessNotConfigured",
        "SERVICE_DISABLED", "API_KEY_SERVICE_BLOCKED",
        "incompatibleParameters", "invalidFilters",
        "missingRequiredParameter", "forbidden"
    }

    if reason not in safe_reasons:
        reason = "Unrecognized API error"

    st.error(f"HTTP {status} — {reason}")
    st.stop()

except requests.exceptions.RequestException:
    st.error("Network connection to YouTube failed.")
    st.stop()

except Exception as error:
    st.error(f"Collection failed: {type(error).__name__}")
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
