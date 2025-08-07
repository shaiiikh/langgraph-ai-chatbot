from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from tools import faq_tool, search_tool, human_tool, needs_human_escalation
from memory import save_conversation

class State(TypedDict):
    user_id: int
    messages: Annotated[list, add_messages]

def get_content(msg):
    return msg["content"] if isinstance(msg, dict) else getattr(msg, "content", "")

def get_role(msg):
    return msg["role"] if isinstance(msg, dict) else getattr(msg, "role", "")

graph_builder = StateGraph(State)

def escalation_node(state: State):
    last_message = get_content(state["messages"][-1])
    if needs_human_escalation(last_message):
        response = human_tool(last_message)
        return {"messages": [{"role": "assistant", "content": response}]}
    return {"messages": []}

def faq_node(state: State):
    last_message = get_content(state["messages"][-1])
    answer, suggestions = faq_tool(last_message)
    
    if answer:
        return {"messages": [{"role": "assistant", "content": answer}]}
    
    if suggestions and len(suggestions) > 0:
        suggestions_text = "Did you mean:\n"
        for i, suggestion in enumerate(suggestions[:3], 1):
            suggestions_text += f"{i}. {suggestion}\n"
        return {"messages": [{"role": "assistant", "content": suggestions_text}]}
    
    return {"messages": []}

def search_node(state: State):
    response = search_tool() + "\n(psst... try asking about car rentals in dubai from my faq)"
    return {"messages": [{"role": "assistant", "content": response}]}

graph_builder.add_node("escalation", escalation_node)
graph_builder.add_node("faq", faq_node)
graph_builder.add_node("search", search_node)

graph_builder.add_edge(START, "escalation")
graph_builder.add_edge("escalation", "faq")
graph_builder.add_edge("faq", "search")
graph_builder.add_edge("escalation", END)
graph_builder.add_edge("faq", END)
graph_builder.add_edge("search", END)

graph = graph_builder.compile()

def chatbot_api(user_id, message):
    state = {"user_id": user_id, "messages": [{"role": "user", "content": message}]}
    
    for event in graph.stream(state):
        for value in event.values():
            if "messages" in value and value["messages"]:
                response = get_content(value["messages"][-1])
                save_conversation(user_id, message, response)
                return response
    
    return "No response generated"

if __name__ == "__main__":
    print("\n============================================")
    print("  welcome to dubai car rental chatbot  ")
    print("--------------------------------------------")
    print("  ask anything about renting cars in dubai!")
    print("  (try: 'what documents do i need?', 'can tourists rent a car?', etc.)")
    print("  type 'exit' anytime to end the chat.")
    print("============================================\n")
    
    while True:
        user_id = input("user id: ")
        if user_id.isdigit():
            user_id = int(user_id)
            break
        print("please enter a numeric user id.")
    
    while True:
        msg = input("you: ")
        if msg.lower() == "exit":
            print("\n============================================")
            print("thank you for chatting with the dubai car rental bot!")
            print("conversation ended. to start again, run: python langgraph_workflow.py")
            print("============================================\n")
            break
        print("bot:", chatbot_api(user_id, msg))