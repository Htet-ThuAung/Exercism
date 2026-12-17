"""Tally the results of a small football competition"""
def tally(rows):
    """
    Arguments:
        rows(list): the result of each match
    Returns:
        list of table format
    """
    
    table = {}
    for match in rows:
        team1, team2, result = match.split(";")

        if team1 not in table:
            table[team1] = {'win':0, 'draw':0, 'loss':0}

        if team2 not in table:
            table[team2] = {'win':0, 'draw':0, 'loss':0}

        if result == 'win':
            table[team1]['win'] += 1
            table[team2]['loss'] += 1

        elif result == 'loss':
            table[team1]['loss'] += 1
            table[team2]['win'] += 1
        else:
            table[team1]['draw'] += 1
            table[team2]['draw'] += 1
        

    sorted_teams = sorted(
        table.items(),
        key=lambda item: (-(item[1]["win"] * 3 + item[1]["draw"]), item[0])
        )
    
    final_table = [f"{'Team':<30} | "
                   f"{'MP':>2} | "
                   f"{'W':>2} | "
                   f"{'D':>2} | "
                   f"{'L':>2} | "
                   f"{'P':>2}"]

    for team, stats in sorted_teams:
        mp = stats['win'] + stats['draw'] + stats['loss']
        points = 3 * stats['win'] + 1 * stats['draw']
        final_table.append(f"{team:<30} | "
                           f"{mp:>2} | " 
                           f"{stats['win']:>2} | "
                           f"{stats['draw']:>2} | " 
                           f"{stats['loss']:>2} | " 
                           f"{points:>2}")

    return final_table