# helper.py
import re
def fetch_stats(selected_user, df):

    if selected_user != 'Overall':
        df = df[df['users'] == selected_user]
    # Number of messages
    num_messages = df.shape[0]

    # Number of words
    words = []
    for message in df['messages']:   
            words.extend(message.split())

    #fetch number of media messages
    num_media_messages = df[df['messages'].str.contains("omitted", case=False, na=False)].shape[0]

    #number of links
    links = []
    for message in df['messages']:
       links.extend(re.findall(r'(https?://\S+)', message))
    num_links = len(links)



    return num_messages, len(words), num_media_messages, num_links

    

    