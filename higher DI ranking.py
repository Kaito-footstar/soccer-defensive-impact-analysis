#Rank defensive events by Defensive Impact
#Higher DI indicates a larger reduction in attacking danger

top_di = masking_data.sort_values(by = 'DI', ascending = False)

top_di[['player.name', 'type.name'] + cols + ['before_goal_distance', 'after_goal_distance', 'before_danger', 'after_danger', 'DI']].head(10)