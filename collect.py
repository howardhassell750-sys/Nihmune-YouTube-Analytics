import os, requests, pandas as pd
from pathlib import Path
from datetime import datetime, timezone

def api(resource, **params):
    r = requests.get('https://www.googleapis.com/youtube/v3/'+resource, params={**params,'key':os.environ['YOUTUBE_API_KEY']}, timeout=30)
    r.raise_for_status()
    return r.json()

def main():
    rows=[]; channels=[]
    for handle in ['@AkumaNihmune','@kissykissyuwu']:
        result=api('channels',part='snippet,statistics,contentDetails',forHandle=handle)['items']
        if not result: raise ValueError(f'Channel not found: {handle}')
        c=result[0]; s=c['statistics']; stamp=datetime.now(timezone.utc).isoformat()
        channels.append(dict(channel=handle,collected_at=stamp,subscribers=s.get('subscriberCount') if not s.get('hiddenSubscriberCount') else None,views=s.get('viewCount'),videos=s.get('videoCount')))
        token=None
        while True:
            p=api('playlistItems',part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],maxResults=50,**({'pageToken':token} if token else {}))
            ids=[i['contentDetails']['videoId'] for i in p['items']]
            if ids:
                for v in api('videos',part='snippet,statistics,contentDetails',id=','.join(ids))['items']:
                    st=v['statistics']; sn=v['snippet']
                    rows.append(dict(channel=handle,video_id=v['id'],title=sn['title'],published_at=sn['publishedAt'],duration=v['contentDetails']['duration'],views=st.get('viewCount'),likes=st.get('likeCount'),comments=st.get('commentCount'),collected_at=stamp))
            token=p.get('nextPageToken')
            if not token: break
    Path('data').mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv('data/videos.csv',index=False)
    path=Path('data/channel_history.csv'); history=pd.DataFrame(channels)
    if path.exists(): history=pd.concat([pd.read_csv(path),history],ignore_index=True)
    history.to_csv(path,index=False)
if __name__=='__main__': main()
