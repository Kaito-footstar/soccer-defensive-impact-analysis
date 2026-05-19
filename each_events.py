#average Defensive Impact by defensive event type

#This analysis helps identify which defensive actions
event_di = masking_data.groupby('type.name')['DI'].mean().sort_values(ascending = False)
print(event_di)