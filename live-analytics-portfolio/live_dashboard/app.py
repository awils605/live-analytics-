from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='LIVE Analytics', page_icon='📊', layout='wide')
DATA = Path(__file__).resolve().parent / 'data'
COLORS = {'Gaming':'#2563eb','Shopping':'#059669','Other':'#ea580c',
          'Non-interacting':'#64748b','Like only':'#2563eb','Comment only':'#059669','Both':'#ea580c'}
CAT = {'game':'Gaming','shop':'Shopping','other':'Other'}
LABELS = {'avg_watch_seconds':'Average watch time (sec)', 'median_watch_seconds':'Median watch time (sec)',
 'viewing_events':'Viewing events','unique_viewers':'Unique viewers','total_watch_hours':'Total watch time (hours)',
 'early_exit_percentage':'Early exit rate (%)','total_interactions':'Likes + comments',
 'interactions_per_100_views':'Interactions per 100 viewing events','avg_views_per_creator':'Average views per creator',
 'avg_views_per_stream':'Average views per watched broadcast','retention_rate':'Seven-day return rate (%)',
 'category':'Content category','hour_of_day':'Hour of day (UTC+8)','follower_range':'Follower range',
 'entry_time':'Time of entry','experience_range':'Creator experience','broadcast_duration':'Broadcast duration',
 'interaction_group':'Initial-day behavior','first_day':'First observed date'}
ORDER = ['Non-interacting','Like only','Comment only','Both']

@st.cache_data
def load(name):
    return pd.read_csv(DATA / f'{name}.csv')

def plot(df, x, y, kind='bar', color=None, order=None, hover=None, title=None, zero=True):
    args=dict(data_frame=df,x=x,y=y,labels=LABELS,template='plotly_white',title=title or LABELS.get(y,y),
              color=color, color_discrete_map=COLORS, hover_data=hover or [],
              category_orders={x:order} if order else {})
    fig=px.line(**args,markers=True) if kind=='line' else px.bar(**args)
    fig.update_layout(height=420,margin=dict(l=15,r=15,t=55,b=45),legend_title_text='',hovermode='closest')
    if zero: fig.update_yaxes(rangemode='tozero')
    if y in ('retention_rate','early_exit_percentage'): fig.update_yaxes(ticksuffix='%')
    if y=='retention_rate': fig.update_yaxes(range=[0,105])
    st.plotly_chart(fig,use_container_width=True)

def select_metric(label, keys, key):
    return st.selectbox(label,keys,format_func=lambda x: LABELS.get(x,x),key=key)

def follower_sort(df):
    return df.assign(_sort=df['follower_range'].str.extract(r'^(\d+)')[0].astype(int)).sort_values('_sort').drop(columns='_sort')

def table(df):
    with st.expander('View source aggregate table'):
        st.dataframe(df.rename(columns=LABELS),hide_index=True,use_container_width=True)

st.sidebar.title('LIVE Analytics')
page=st.sidebar.radio('Explore', ['Overview','Content & entry timing','Hourly engagement','Creator performance','Viewer retention','Experiment proposal'])
st.sidebar.divider()
st.sidebar.caption('KuaiLive • May 5–25, 2025 • China Standard Time (UTC+8)')
st.sidebar.markdown('[Dataset documentation](https://imgkkk574.github.io/KuaiLive/detailed_statistics.html)')
st.sidebar.caption('Independent portfolio project. Not TikTok platform data.')
st.title(page if page!='Overview' else 'LIVE Analytics | Engagement & retention')
st.caption('Observed livestream behavior in a selected sample of Kuaishou users. Results are descriptive or observational unless stated otherwise.')

if page=='Overview':
    counts=load('counts').set_index('dataset')['records']; cats=load('categories'); ret=load('retention')
    a,b,c,d=st.columns(4)
    a.metric('Viewing events',f"{counts['clicks']:,}")
    b.metric('Sampled users',f"{counts['users']:,}")
    c.metric('Recorded likes + comments',f"{counts['likes']+counts['comments']:,}")
    d.metric('Study period','21 days')
    st.subheader('Executive findings')
    st.markdown('''**Content:** Gaming had the longest average watch time (163.61 seconds). Other content generated the most total watch hours.\n\n**Timing:** Average watch time and interaction volume peaked at 20:00 China Standard Time.\n\n**Creators:** Follower count and experience were generally associated with engagement; watch time plateaued for longer broadcasts.\n\n**Retention:** Initial-day interaction did not consistently predict higher return rates. A proposed randomized experiment would test whether a comment prompt changes retention.''')
    a,b=st.columns(2)
    with a: plot(cats.assign(category=cats.category.map(CAT)),'category','avg_watch_seconds',color='category')
    with b: plot(ret,'interaction_group','retention_rate',color='interaction_group',order=ORDER,hover=['total_viewers','returning_viewers'])
    st.info('The source selected active users based on behavior across the study period. These results do not represent all platform users and do not establish causation.')
elif page=='Content & entry timing':
    st.subheader('Q1 | Which categories generate the highest average watch time?')
    df=load('categories'); df['category']=df.category.map(CAT)
    metric=select_metric('Content performance metric',['avg_watch_seconds','median_watch_seconds','total_watch_hours','viewing_events','unique_viewers','early_exit_percentage'],'cat')
    plot(df,'category',metric,color='category',order=['Gaming','Shopping','Other']); table(df)
    st.caption('Unique viewers may appear in multiple categories; averages use recorded viewing events.')
    st.subheader('Supplementary analysis | When viewers join a stream')
    entry=load('entry'); metric=select_metric('Entry timing metric',['avg_watch_seconds','median_watch_seconds','early_exit_percentage','viewing_events'],'entry')
    plot(entry,'entry_time',metric,kind='line',order=entry.entry_time.tolist()); table(entry)
    st.caption('Viewers joining later had shorter observed watch times. Remaining broadcast duration and other factors may confound this association.')
elif page=='Hourly engagement':
    st.subheader('Q2 | What time of day generates the most engagement?')
    df=load('hourly').merge(load('interactions'),on='hour_of_day',validate='one_to_one').sort_values('hour_of_day')
    df['interactions_per_100_views']=df.total_interactions/df.viewing_events*100
    metric=select_metric('Hourly metric',['avg_watch_seconds','total_interactions','interactions_per_100_views','viewing_events','unique_viewers','total_watch_hours','early_exit_percentage'],'hour')
    peak=df.loc[df[metric].idxmax()]; st.metric('Highest observed value',f"{peak[metric]:,.2f}",f"{int(peak.hour_of_day):02}:00 CST",delta_color='off')
    plot(df,'hour_of_day',metric,kind='line'); table(df)
    st.caption('Interactions per 100 views compares clock-hour event totals with clock-hour viewing entries; it is not the share of viewers interacting.')
elif page=='Creator performance':
    st.subheader('Q3 | What characteristics are associated with higher-performing creators?')
    tab1,tab2,tab3,tab4=st.tabs(['Follower count','Content category','Experience','Broadcast duration'])
    with tab1:
        df=follower_sort(load('followers')); metric=select_metric('Creator metric',['avg_watch_seconds','avg_views_per_creator','avg_views_per_stream'],'follow')
        plot(df,'follower_range',metric,hover=['creators','eligible_creators'],order=df.follower_range.tolist()); table(df)
        st.caption('Watch time averages weight creators equally and require at least 30 viewing events; viewing volume measures include all observed creators. Views per stream use watched broadcasts only.')
    with tab2:
        df=follower_sort(load('category_followers')); df['category']=df.category.map(CAT)
        selected=st.multiselect('Content categories',['Gaming','Shopping','Other'],default=['Gaming','Shopping','Other'])
        min_creators=st.slider('Minimum observed creators per group',1,100,1)
        metric=select_metric('Category metric',['avg_watch_seconds','median_watch_seconds','early_exit_percentage','viewing_events'],'catfollow')
        order=df.follower_range.drop_duplicates().tolist(); shown=df[df.category.isin(selected)&(df.creators>=min_creators)]
        if shown.empty: st.warning('No groups match your filters.')
        else: plot(shown,'follower_range',metric,kind='line',color='category',order=order,hover=['creators','viewing_events']); table(shown)
        st.caption('Event-weighted averages. Creators may appear in multiple categories. Sparse groups can be unstable; the filter suppresses groups, not individual creators.')
    with tab3:
        df=load('experience'); metric=select_metric('Experience metric',['avg_watch_seconds','avg_views_per_creator'],'experience')
        plot(df,'experience_range',metric,kind='line',order=df.experience_range.tolist(),hover=['creators']); table(df)
        st.caption('Eligible creators have at least 30 viewing events and nonnegative experience at the study start.')
    with tab4:
        df=load('duration'); metric=select_metric('Broadcast metric',['avg_watch_seconds','median_watch_seconds','early_exit_percentage','viewing_events'],'duration')
        plot(df,'broadcast_duration',metric,kind='line',order=df.broadcast_duration.tolist(),hover=['streams']); table(df)
        st.caption('Event-weighted averages. Longer streams provide more opportunity for longer viewing.')
elif page=='Viewer retention':
    st.subheader('Q4 | Are viewers who comment or like more likely to return?')
    df=load('retention'); daily=load('daily_retention')
    a,b,c=st.columns(3); a.metric('Eligible viewers',f'{df.total_viewers.sum():,}'); b.metric('Adjusted odds ratio','0.676'); c.metric('95% confidence interval','0.584–0.784')
    plot(df,'interaction_group','retention_rate',color='interaction_group',order=ORDER,hover=['total_viewers','returning_viewers']); table(df)
    st.markdown('**Four-group chi-square:** χ² = 239.034, df = 3, p < .001. **Date-adjusted logistic regression:** any interaction vs. no interaction, OR = 0.676, p < .001. **May 5 binary sensitivity analysis:** p = 1.00.')
    st.subheader('Retention by first observed date')
    groups=st.multiselect('Interaction groups',ORDER,default=ORDER)
    if groups: plot(daily[daily.interaction_group.isin(groups)],'first_day','retention_rate',kind='line',color='interaction_group',hover=['total_viewers','returning_viewers']); table(daily[daily.interaction_group.isin(groups)])
    else: st.warning('Select at least one interaction group.')
    st.info('Return means at least one recorded viewing event on days 1–7 after the first observed day. Interaction is measured on day 0. Active-user selection and residual confounding limit interpretation. Odds ratios are not risk ratios.')
else:
    st.subheader('Proposed randomized A/B experiment — not conducted')
    a,b=st.columns(2)
    with a: st.markdown('**Control (50%)**\n\nStandard livestream experience.')
    with b: st.markdown('**Treatment (50%)**\n\nOptional comment prompt after 30 seconds of viewing.')
    st.markdown('**Primary outcome:** Seven-day return rate. **Secondary metrics:** likes, comments and watch time. **Guardrails:** early exits and exits after the prompt. Randomize by viewer and analyze all assigned viewers (intention to treat).')
    st.subheader('Power analysis | Planning assumptions')
    a,b,c=st.columns(3); a.metric('Baseline retention','97%'); b.metric('Target retention','98%'); c.metric('Required viewers','7,578')
    st.caption('3,789 per group; two-sided α = 0.05, 80% power, 1 percentage point minimum detectable difference. Baseline is assumed and must be verified against live platform data.')
    st.info('No prospective trial was performed. No synthetic efficacy results are presented. This proposal tests a possible causal intervention, not an established improvement.')
    st.subheader('Product opportunities to test')
    st.markdown('Test optional midstream recaps, discovery of engaging categories, scheduling recommendations and creator guidance using controlled experiments before scaling.')
