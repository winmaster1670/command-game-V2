def check_event_stats(looking, stat):

    #FORREST ===========================

    if looking == "bow_string":
        if stat == "item":
            return "bow_string"
        if stat == "amount":
            return 1
        if stat == "desc":
            return " you walk around the forrest and get increasingly bored, you start playing with some strands of grass you found until you realise you've made a bow_string, sweet! \n [blue]1 bow_string added to inventory"
        if stat == "rarity":
            return 3
        if stat == "conversation":
            return None

    if looking == "apple":
        if stat == "item":
            return "apple"
        if stat == "amount":
            return 1
        if stat == "desc":
            return " while exploring you find an apple on the ground, sweet! \n [blue]1 apple added to inventory[/blue]"
        if stat == "rarity":
            return 2
        if stat == "conversation":
            return None

    if looking == "boar":
        if stat == "item":
            return None
        if stat == "amount":
            return None
        if stat == "desc":
            return " you were peacefully enjoying the scenery when you hear brushes rustling you draw your weapon then you realise it's just a dumb boar"
        if stat == "rarity":
            return 1
        if stat == "conversation":
            return None

    if looking == "birch_wood":
        if stat == "item":
            return "birch_wood"
        if stat == "amount":
            return 1
        if stat == "desc":
            return " while exploring you find a cool looking stick, maybe you could use this to craft something, sweet! \n [blue]1 birch_wood added to inventory[/blue]"
        if stat == "rarity":
            return 3
        if stat == "conversation":
            return None

    #SMALL_TOWN=========================

    if looking == "bread":
        if stat == "item":
            return "bread"
        if stat == "amount":
            return 1
        if stat == "desc":
            return " while walking around town you find some bread on the ground, nice! \n [blue]1 bread added to inventory[/blue]"
        if stat == "rarity":
            return 2
        if stat == "conversation":
            return None

    if looking == "window_washing":
        if stat == "item":
            return "gold"
        if stat == "amount":
            return 5
        if stat == "desc":
            return " while exploring an elderly man asks if you can wash his windows for him, do you accept this quest?"
        if stat == "conversation":
            return "window_washing"