#import the random package, that allows us to pick random items from a list
import random
#list of jokes we create a list
jokes=(
    "Why do Python programmers prefer dark mode? Because light attracts bugs! 🐛",
    "Why did the Python developer go broke? Because he used up all his cache.",
    "I told my computer I needed a break… now it won’t stop sending me KitKat ads.",
    "Why do programmers love Python? Because it has great *byte* 😄",
    "Why did the developer go broke? Because he lost his domain in a variable!",
    "Why do Python programmers wear glasses? Because they can't C! 🤓",
    "What is a programmer’s favorite place? The Foo Bar.",
    "Why did the function return early? Because it had a timeout!",
    "How do you comfort a JavaScript bug? You console it. (Python just fixes it 😎)",
    "Why did Python get promoted? Because it had great class!"
)
selected_joke=random.choice(jokes)
print("\n Jokes on you fellow developers!")
print(selected_joke)