#Beginner project to pull soccer games and times off the internet

# import requests

# # This function requests a variable of "league" from espn to get upcoming games
# def get_soccer_scores(league = "fifa.world"):
    
#     url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard"

#     try:
#         response = requests.get(url)                    
#         response.raise_for_status()                     # Triggers except block if website is down
#         data = response.json()                          # Formats data from espn to a json string
#         events = data.get("events", [])
#         return data                          
#     except requests.exceptions.RequestException as e:
#         print(f"ERROR: {e}")
#         return None
    
# # Test to see if successful    

# # soccer_data = get_soccer_scores("fifa.world")
# # if soccer_data:
# #     print("Successfully pulled the data!")
# #     # Printing just the league name from the data to prove it works
# #     print("League:", soccer_data['leagues'][0]['name'])

# # Isolate match list

#     events = data.get("events", [])
     
#     # For loop to iterate over each match
#     for event in events:
#         match_name = event.get("name")
#         status = event.get("status", {}).get("type", {}).get("detail")

#         # Extracting teams and scores
#         competition = event.get("competitions", [{}][0])
#         competitiors = competition.get("competitors", [])

#         team1_name = competitors[0].get("team", {}).get("dsiplayName")
#         team1_score = competitors[0].get("score", "0")

#         team1_name = competitors[1].get("team", {}).get("dsiplayName")
#         team1_score = competitors[1].get("score", "0")

#         print(f"{match_name}")
#         print(f"Status: {status}")
#         print(f"Score: {team1_name} ({team1_score}) vs {team2_name} ({team2_score})")

# if __name__ == "__main__":
#     get_soccer_scores("fifa.world")

# AI CORRECTED
# Beginner project to pull soccer games and times off the internet
# Test 2

import requests
from datetime import datetime, timedelta

def get_soccer_scores(league):
    current_date = datetime.now()
    
    print(f"\n=== FETCHING 7-DAY SCHEDULE FOR: {league.upper()} ===")
    
    has_any_matches = False # Track if we found *any* games at all this week
    
    for day_offset in range(7):
        date_str = current_date.strftime("%Y%m%d")
        display_date = current_date.strftime("%A, %B %d, %Y")
        
        url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{league}/scoreboard?dates={date_str}"

        try:
            response = requests.get(url)                    
            response.raise_for_status()                     
            data = response.json()                          
            
            events = data.get("events", [])
             
            if not events:
                current_date += timedelta(days=1)
                continue  

            # We found at least one day with matches!
            has_any_matches = True
            print(f"\n📅 {display_date}")
            print("=" * 40)

            for event in events:
                match_name = event.get("name")
                status = event.get("status", {}).get("type", {}).get("detail")

                competition = event.get("competitions", [{}])[0]
                competitors = competition.get("competitors", []) 

                if len(competitors) >= 2:
                    team1_name = competitors[0].get("team", {}).get("displayName") 
                    team1_score = competitors[0].get("score", "0")

                    team2_name = competitors[1].get("team", {}).get("displayName") 
                    team2_score = competitors[1].get("score", "0")

                    print(f"  ⚽ {match_name}")
                    print(f"     Status: {status}")
                    print(f"     Score: {team1_name} ({team1_score}) vs {team2_name} ({team2_score})")
                    print("     " + "-" * 30)

        except requests.exceptions.RequestException as e:
            print(f"ERROR fetching data for {display_date}: {e}")
            
        current_date += timedelta(days=1)

    if not has_any_matches:
        print(f"\nNo matches scheduled anywhere in the next 7 days for this league.")

# --- NEW: Menu and User Input Selection ---
def select_league():
    # A dictionary mapping menu choices to ESPN API league codes
    leagues = {
        "1": ("English Premier League", "eng.1"),
        "2": ("Major League Soccer (USA)", "usa.1"),
        "3": ("Spanish LaLiga", "esp.1"),
        "4": ("Italian Serie A", "ita.1"),
        "5": ("German Bundesliga", "ger.1"),
        "6": ("International / FIFA", "fifa.world"),
        "7": ("USL Championship", "usa.usl.1")
    }
    
    while True:
        print("\n=== SOCCER SCHEDULE TRACKER ===")
        for key, value in leagues.items():
            print(f"[{key}] {value[0]}")
        
        choice = input("\nSelect a league number to view (or type 'q' to quit): ").strip()
        
        if choice.lower() == 'q':
            print("Goodbye!")
            return None
            
        if choice in leagues:
            # Return the API code (e.g., "usa.1")
            return leagues[choice][1]
        else:
            print("\n❌ Invalid choice! Please type a number between 1 and 7.")

if __name__ == "__main__":
    # 1. Ask the user what they want to see
    selected_code = select_league()
    
    # 2. If they didn't quit, pass their selection into your scoreboard function
    if selected_code:
        get_soccer_scores(selected_code)