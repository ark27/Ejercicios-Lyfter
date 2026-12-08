prize_type = ["bronze", "silver", "gold", "platinum", "diamond", "Super Nova"]
winners = ["John", "Silvana", "Rachel", "David", "Trazy", "Daniel"]

for index in range (0, len(prize_type)):
    index_prize = (prize_type[index])
    index_winners = (winners[index])
    print (f"{index_winners} won the {index_prize} prize")        
