#Generate detail information for each defensive event category

event_di = masking_data.groupby('type.name')['DI'].describe()
print(event_di)