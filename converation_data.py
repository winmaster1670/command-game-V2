def check_conversation_stats(looking, stat):

    if looking == "window_washing":
        if stat == "options":
            return "accept", "decline"
        if stat == "open_text":
            return " while exploring the town an elderly man asks if you can wash his windows for him. \n type [yellow]'accept'[/yellow] to accept the quest or [yellow]'decline'[/yellow] to decline the quest"
        if stat == "accept_text":
            return " you decide to help the elderly man, he thanks you and after an hour of work he rewards you wil 5 gold \n [blue]5 gold added to inventory[/blue]"
        if stat == "decline_text":
            return "you decline the man saying you're just too busy at the moment before swiftly leaving"
        if stat == "reward":
            return "gold"
        if stat == "amount":
            return 5