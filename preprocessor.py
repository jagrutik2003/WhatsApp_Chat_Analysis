import re
import pandas as pd

def preprocess(data):
    pattern = r'\d{1,2}/\d{1,2}/\d{2,4},\s\d{1,2}:\d{2}\s?(?:am|pm)\s[–-]\s'

    # Split into messages and dates
    messages = re.split(pattern, data)[1:]
    dates = re.findall(pattern, data, flags=re.IGNORECASE)

    # Replace narrow no-break spaces (\u202F) with normal spaces
    dates = [d.replace('\u202f', ' ') for d in dates]

    # Build initial dataframe
    df = pd.DataFrame({'user_messages': messages, 'message_date': dates})

    # Convert message_date to datetime
    df['message_date'] = pd.to_datetime(df['message_date'], format='%d/%m/%Y, %I:%M %p - ')
    df.rename(columns={'message_date': 'date'}, inplace=True)

    # Remove WhatsApp system messages like encryption notice
    df = df[~df['user_messages'].str.contains("Messages and calls are end-to-end encrypted", na=False)]

    # Extract user and actual message
    users = []
    clean_messages = []

    for message in df['user_messages']:
        entry = re.split(r'(.+?):\s', message, maxsplit=1)
        if len(entry) >= 3:
            users.append(entry[1])       # username
            clean_messages.append(entry[2])  # actual message
        else:
            users.append('notification')
            clean_messages.append(entry[0])  # system / group notification

    # Add to dataframe
    df['users'] = users
    df['messages'] = clean_messages
    df.drop(columns=['user_messages'], inplace=True)

    # Extract date parts
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minute'] = df['date'].dt.minute

    return df
