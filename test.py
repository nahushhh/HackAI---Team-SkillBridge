import requests

def fetch_working_youtube_links(query, api_key, max_results=10):
    """
    Takes a natural language query and returns real YouTube links using the V3 API.
    """
    endpoint = "https://www.googleapis.com/youtube/v3/search"
    
    # Set up our query parameters
    params = {
        "part": "snippet",
        "q": query,           # The natural language string from Gemini
        "type": "video",      # Only return videos (no channels or playlists)
        "maxResults": max_results,
        "key": api_key
    }
    
    print(f"Searching YouTube for: '{query}'...\n")
    response = requests.get(endpoint, params=params)
    
    # Check if the request was successful (HTTP 200 OK)
    if response.status_code == 200:
        data = response.json()
        items = data.get("items", [])
        
        if not items:
            print("No videos found for this query.")
            return

        # Loop through the results and extract what we need
        for index, item in enumerate(items, start=1):
            # Extract the actual, real video ID 
            video_id = item["id"]["videoId"]
            
            # Extract title and channel for display purposes
            title = item["snippet"]["title"]
            channel = item["snippet"]["channelTitle"]
            
            # Construct the guaranteed working link
            valid_url = f"https://www.youtube.com/watch?v={video_id}"
            
            print(f"{index}. {title}")
            print(f"   Channel: {channel}")
            print(f"   Link: {valid_url}\n")
            
    else:
        print(f"API Error {response.status_code}: {response.text}")

# --- Test it out ---
if __name__ == "__main__":
    # 1. Paste your Google Cloud / YouTube Data API Key here
    YOUTUBE_API_KEY = API_KEY
    
    # 2. Simulate the natural language query your Gemini model would generate
    # based on the user's skill (Data Science) and level (2).
    simulated_gemini_output = "data science fundamentals and basic statistics for very beginners"
    
    # 3. Run the function
    fetch_working_youtube_links(simulated_gemini_output, YOUTUBE_API_KEY)