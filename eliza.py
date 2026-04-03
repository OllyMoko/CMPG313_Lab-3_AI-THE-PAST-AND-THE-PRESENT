from nltk.chat.util import Chat, reflections

pairs = [
    [r"Hello|Hi", ["Hi! How are you doing today?", "Hello! How are you feeling today"]],
    [r"My name is (.*)", ["Hello, %1. I'm Eliza. Nice to meet you."]],
    [r"I feel (.*)", ["It sounds like you're feeling %1. Would you like to talk about why you're feeling %1?"]],
    [r"Because (.*)", ["Hmm, that's definitely an understandable reason. would you like talk about why the fact that %1 makes you feel that way?"]],
    [r"I need more (.*)", ["Its interesting that you mention needing more %1. would you like to talk about why you've felt that way lately?"]]
]

def get_eliza_response(user_input: str) -> str:

    eliza = Chat(pairs, reflections)
    response = eliza.respond(user_input)
    return response if response else "I'm sorry. I don't understand"

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    eliza_chat = Chat(pairs, reflections)
    eliza_chat.converse()