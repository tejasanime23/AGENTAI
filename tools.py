import webbrowser

def open_website(url):
    print("Opening:", url)
    webbrowser.open(url)

def google_search(query):
    search_url = f"https://www.google.com/search?q={query}"
    print("Searching:", query)
    webbrowser.open(search_url)