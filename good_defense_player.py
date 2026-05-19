#the total Defensive Impact by player

#all defensive actions during the match
player_di = masking_data.groupby('player.name')['DI'].sum().sort_values(ascending = False)
print(player_di.head(10))