import pandas as pd

# Load the Excel file into a DataFrame
df = pd.read_csv('events.csv')

# Display the first few rows of the DataFrame to check the data
# Select and display only specific columns
pd.set_option("display.max_rows",None)
# df_selected = df[['Team1', 'Team2','MatchNumber','City','WinningTeam','Margin']]
# print(df_selected)

# df = df[df['Team1'] == 'Royal Challengers Bangalore']
# print(df_selected.head(10))
# print(df.shape)
# print(df_selected.columns)
print(df)


