import requests

def get_random_fact():
    url = "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en"
    response = requests.get(url)
    if response.status_code == 200:
        print(f"FULL JSON RESPONSE: {response.json()}")
        facts_data = response.json()
        return f"{facts_data['text']}"
    else:
        return "FAILED TO RETRIEVE JOKE!"
def main():
    print("Welcome to the Universe of Useless Knowledge! \n \n \n \n **Powered by uselessfacts API")
    while True:
        user_input = input("Press Enter to  get a new joke, or type 'q' or 'exit' to quit: ")
        if user_input in ("q", "exit"):
            print("Goodbye!")
            break
        fact = get_random_fact()
        print(fact)

if __name__ == "__main__":
    main()
