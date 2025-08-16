import streamlit as st
import preprocessor, helper
from collections import Counter
import emoji
import seaborn as sns
import matplotlib.pyplot as plt

st.sidebar.title("Whatsapp chat analyzer")

uploaded_file = st.sidebar.file_uploader("Choose a file")
if uploaded_file is not None:
    # To read file as bytes:
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocessor.preprocess(data)

    st.dataframe(df)

    # fetch unique users
    user_list = df["users"].unique().tolist()
    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox(
        "Show analysis with respect to", user_list
    )

    if st.sidebar.button("Show Analysis"):
        num_messages, words, num_media_messages, num_links = helper.fetch_stats(selected_user, df)

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.header("Total Messages")
            st.title(num_messages)

        with col2:
            st.header("Total Words")
            st.title(words)
        
        with col3:
            st.header("Total Media Messages")
            st.title(num_media_messages)

        with col4:
            st.header("Total Links")
            st.title(num_links)

    active_users = df['users'].value_counts().head()
    st.dataframe(active_users)

    common_words = Counter(" ".join(df['messages']).split()).most_common(20)
    st.dataframe(common_words)


    emojis = []
    for message in df['messages']:
       emojis.extend([c for c in message if emoji.is_emoji(c)])
    emoji_count = Counter(emojis).most_common(10)
    st.dataframe(emoji_count)


    timeline = df.groupby(df['date'].dt.to_period('M')).count()['messages'].reset_index()
    timeline['date'] = timeline['date'].dt.to_timestamp()
    st.line_chart(data=timeline, x='date', y='messages')


    activity_heatmap = df.pivot_table(index="day", columns="year", values="messages", aggfunc="count").fillna(0)
    fig, ax = plt.subplots()
    sns.heatmap(activity_heatmap, ax=ax)
    st.pyplot(fig)
