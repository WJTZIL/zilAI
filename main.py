import alien_gambit
import enter_url
import type_in_twitch_chat
import type_in_discord
import type_code

def main():
    print("zilAI | the AI that does the functions its programmed to do.")
    print("zilAI: What do you want me to do?")

    print("Options: ")
    print("1. Do the Alien Gambit")
    print("2. Enter a URL")
    print("3. Type in Twitch chat")
    print("4. Type in Discord chat")
    print("5. Type code")

    text = input("You: ")

    if text == "1":
        alien_gambit.main()
    elif text == "2":
        enter_url.main()
    elif text == "3":
        type_in_twitch_chat.main()
    elif text == "4":
        type_in_discord.main()
    elif text == "5":
        type_code.main()
    else:
        print("zilAI: Invalid option. Please choose a valid option.")
        main()

if __name__ == "__main__":
    main()