import requests
from bs4 import BeautifulSoup
import time

def get_latest_episode(url):
    """
    Get the latest episode number for a Webtoon series.
    
    Args:
        title_no (int): The Webtoon series ID (e.g., 95)
        language (str): Language code (default: "en")
    
    Returns:
        int: Latest episode number, or -1 if failed
    """
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0",
        "Accept": "text/html,application/xhtml+xml,application/xml",
        "Accept-Language": "en-US,en;q=0.5",
        "Accept-Encoding": "gzip, deflate",
        "Connection": "keep-alive",
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        # Find all episode list items
        episodes = soup.select('li._episodeItem[data-episode-no]')

        update_date = soup.select_one('p.day_info').get_text().strip().split()[-1]
        print(update_date)

        if not episodes:
            print("No episodes found. Page structure may have changed.")
            return -1

        # Extract episode numbers and find the max
        episode_numbers = [
            int(ep.get('data-episode-no')) for ep in episodes if ep.get('data-episode-no').isdigit()
        ]

        return max(episode_numbers) if episode_numbers else -1

    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return -1
    except Exception as e:
        print(f"Error parsing page: {e}")
        return -1


# === Test it ===
if __name__ == "__main__":
    TITLE_NO = 95  # Replace with your desired Webtoon's titleNo

    print("Checking latest episode...")
    lst = ["https://www.webtoons.com/en/graphic-novel/the-amazing-spider-man-2022/list?title_no=8475", "https://www.webtoons.com/en/fantasy/tower-of-god/list?title_no=95"]
    for url in lst:
        latest = get_latest_episode(url)
        if latest > 0:
            print(f"✅ Latest episode for {url}: {latest}")
        else:
            print(f"❌ Could not retrieve episode info for {url}.")