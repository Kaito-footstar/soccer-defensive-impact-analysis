import json
import pandas as pd
import numpy as np

#Import JSON data file from StatsBomb open data
with open('18245.json', 'r', encoding = 'utf-8') as f:
    data = json.load(f)

#Normalized JSON structure
df = pd.json_normalize(data)

#Display all columns for feature inspection
pd.set_option('display.max_columns', 118)


#Select only columns required for defensive impact analysis
using_data = ['index','type.name','location','timestamp','minute','second','duration','period','player.name','team.name','duel.outcome.name','possession_team.name','play_pattern.name','interception.outcome.name','under_pressure','shot.statsbomb_xg','shot.end_location']

#'index' columns is renamed to 'df_index' to avoid confusion
df_using_data = df[using_data].rename(columns={'index': 'df_index'})


#Split location list [x, y] into separate columns
df_using_data[['location_x', 'location_y']] = df_using_data['location'].apply(lambda loc: pd.Series([loc[0], loc[1]] if isinstance(loc, list) and len(loc) == 2 else [np.nan, np.nan]))

#The gaol is at x=120, y=40
GOAL = {'x': 120, 'y': 40}

#Calculate distance to the goal from event location
df_using_data['goal_distance'] = np.sqrt((GOAL['x'] - df_using_data['location_x']) ** 2 + (GOAL['y'] - df_using_data['location_y']) ** 2)

#Calculate the angle to the goal from the event location
df_using_data['goal_angle'] = np.arctan2(abs(GOAL['y'] - df_using_data['location_y']), abs(GOAL['x'] - df_using_data['location_x']))

#List of defensive action types
DEFENCE_EVENTS = ['Block', 'Interception', 'Pressure', 'Clearance', 'Duel', '50/50', 'Ball Recovery']

#Using only defensive events that have location data
masking_data = df_using_data[df_using_data['type.name'].isin(DEFENCE_EVENTS) & df_using_data['location'].notnull()]


#Find the event right before and right after each defensive action
#How danger changed because of the defense
masking_data['before_index'] = masking_data['df_index'] - 1
masking_data['after_index'] = masking_data['df_index'] + 1

#Remove cases where there is no before or after event
max_index = df_using_data['df_index'].max()
masking_data = masking_data[(masking_data['before_index'] >= 0) & (masking_data['after_index'] <= max_index)]

#Create a new table using the original event order
ref = df_using_data.set_index('df_index')

#Get the events that happened before and after each defensive action
before_df = ref.loc[masking_data['before_index']]
after_df = ref.loc[masking_data['after_index']]

cols = ['location_x', 'location_y', 'goal_distance', 'goal_angle']

before_df = before_df[cols]
after_df = after_df[cols]

#Add prefixes so we know which is before and which is after
before_df = before_df.add_prefix('before_')
after_df = after_df.add_prefix('after_')

#Match up the indeces so we can combine the data
before_df.index = masking_data.index
after_df.index = masking_data.index

masking_data = pd.concat([masking_data, before_df, after_df], axis = 1)

'''
(masking_data['before_goal_distance'] - masking_data['after_goal_distance']).describe()
masking_data[['before_goal_distance', 'after_goal_distance']].isnull()
'''

#---------------------------------

#DEFENSIVE IMPACT MODEL

#Create first model simply

#Defensive impact = A defensive action is good if it reduces danger
#Danger = how close to goal and how central the position
#If danger goes down, the defensive action has positive impact
#If danger goes up, the defensive action has negative impact


#First, danger depends on distance only
#Add 1 to avoid dividing by zero when very close to goal
masking_data['before_danger'] = 1 / (masking_data['before_goal_distance'] + 1)
masking_data['after_danger'] = 1 / (masking_data['after_goal_distance'] + 1)

masking_data['DI'] = (masking_data['before_danger'] - masking_data['after_danger'])

#Second, include angle
masking_data['before_danger'] = (np.cos(masking_data['before_goal_angle']) / (masking_data['before_goal_distance'] + 1))
masking_data['after_danger'] = (np.cos(masking_data['after_goal_angle']) / (masking_data['after_goal_distance'] + 1))

masking_data['DI'] = (masking_data['before_danger'] - masking_data['after_danger'])

#show the table
masking_data[['player.name', 'type.name'] + cols + ['before_goal_distance', 'after_goal_distance', 'before_danger', 'after_danger', 'DI']].head()

#---------------------------------
#Heypothesis

#Defensive action reduce attacking danger.
#This project investigates how much the attacking danger is reduced by defensive action.
#This reveals the value of defense.

#This project's goal is to measure defensive values.

#----------------------------------
#Idea

#First, Danger is caluculated using
# - distance to goal
# - angle to goal

#Defensive Impact (DI) measures how much the danger changed before and after a defensive action.

#Positive DI is danger decreased
#Negative DI is danger increased

#----------------------------------
#Results

#Blocks and clearances showed high DI values.
#Elite defenders such as Varane and Ramos ranked highly.

#----------------------------------
#Consideration

#Blocks and clearances showd high DI values → the ball goes further from the goal than tackle and duel.

#Pressure actions sometimes showed lower or negative DI
#Because their effects may appear several events later.

#----------------------------------
#Key Findings

#Pressure actions sometimes showed lower or negative DI
#This suggests that pressure may not reduce danger immediately.

#Instead, pressure may influence later events by
# - limiting passing options
# - forcing backward passes
# - slowing attacking tempo

#Some defensive actions have delayed effects that cannot be captured using only one-event transitions.

#----------------------------------
#Limitations

#This model uses only one-event transitions.
#It only compares before event and after event

#This model does not include
# - tracking data
# - player positioning
# - defensive shape

#This model is still simple

#-----------------------------------
#Future Improvements

# - use multiple future events
# - apply machine learning models
# - include tracking data

#These improvements may create more realistic and valuable defensive evaluations.
#Including these improvements is dfficult for me to use only StatsBomb open data and work alone.
