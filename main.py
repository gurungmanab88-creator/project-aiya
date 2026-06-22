# from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
# import torch
# from rational_layer.scorer import score_response
# from memory_layer import memory 
#
#
# model_name = "mistralai/Mistral-7B-Instruct-v0.2"
#
# # Quantiazation Config for transormer 5
# bnb_config = BitsAndBytesConfig(
#     load_in_4bit = True,
#     bnb_4bit_quant_type = "nf4",
#     bnb_4bit_compute_dtype = torch.bfloat16,
#     bnb_4bit_use_double_quant = True,
#
# )
#
# #loading tokenizer and model
#
# tokenizer = AutoTokenizer.from_pretrained(model_name)
# model = AutoModelForCausalLM.from_pretrained(
#     model_name,
#    # dtype=torch.float16, # Gpu - friendly precisoion
#     device_map = "auto", # automatic loading on gpu or cpu
#     #load_in_4bit=True # for reducing vram usage
#     quantization_config = bnb_config
#
# )
# # adding multi_response selection to generate multiple candidate
#
# def alya_reply(prompt, num_candidates = 3):
#     # sending instructions to alya
#     responses = []
#     inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
#     for _ in range(num_candidates):
#         outputs = model.generate(
#             **inputs,
#             max_new_tokens = 80,#number of tokens to generate
#             do_sample = True,#randomness
#             temperature = 0.7 # this control creativity
#         )
#         response = tokenizer.decode(outputs[0], skip_special_tokens=True)
#         score = score_response(response)
#         responses.append((response, score))
#     
#     # Adding for constant replying of back and forth prompts 
#     conversation_history = []
#
#     while True:
#         user_input = input("You: ")
#         if user_input.lower() in ["quit", "exit"]:
#             break
#
#         # instruction for alya
#         reasoning_prompt = f"Anser logically and step by step. Do not invent personal background.\n\n{user_input}"
#
#         # Reply of Alya
#         alya_response = alya_reply(reasoning_prompt)
#
#         # saving in history
#
#         conversation_history.append(f"You : {user_input}")
#         conversation_history.append(f"ALya : {alya_response}")
#
#         print("ALya:", alya_response)
#
#   # reasoning_prompt 
#     
#     #inputs = tokenizer(prompt, return_tensors = "pt").to(model.device)
#     #outputs = model.generate(
#         #**inputs,
#         #max_new_tokens = 80, #number of tokens to generate
#         #do_sample = True, #randomness
#         #temperature = 0.7 # this control creativity
#     #)
#     #return tokenizer.decode(outputs[0], skip_special_tokens=True)
#
#     
#
#     #selecting the best response
#     best_response = max(responses, key=lambda x: x[1])[0]
#     return best_response
#
# print(alya_reply("Hello Alya, how are you?"))

#   -------main.py after structutured-------
from models.mistral_loader import model, tokenizer
from rational_layer.scorer import score_response
from prompt_layer.builder import build_prompt
from memory_layer.memory import add_to_memory
from tool_layer.actions import tool_router

# User's Edge browser tabs metadata
edge_all_open_tabs = [
    {
        "pageTitle": "Home - Microsoft Azure",
        "pageUrl": "https://portal.azure.com/?utm_source=copilot.com",
        "tabId": 338500697,
        "isCurrent": True
    }
]

def get_browser_context():
    """
    Returns info about the current active tab.
    """
    current_tab = next((tab for tab in edge_all_open_tabs if tab["isCurrent"]), None)
    return current_tab

def alya_reply(prompt, num_candidates=3):
    responses = []
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    for _ in range(num_candidates):
        outputs = model.generate(
            **inputs,
            max_new_tokens=200,
            do_sample=True,
            temperature=0.7
        )
        response = tokenizer.decode(outputs[0], skip_special_tokens=True)
        score = score_response(response)
        responses.append((response, score))

    best_response = max(responses, key=lambda x: x[1])[0]
    return best_response

# Chat loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ["quit", "exit"]:
        break

    # Tool check
    tool_result = tool_router(user_input)
    if tool_result:
        alya_response = f"(Tool result) {tool_result}"
    else:
        # Inject browser context into prompt
        tab = get_browser_context()
        context_info = ""
        if tab:
            context_info = f"(Note: You are currently viewing {tab['pageTitle']} at {tab['pageUrl']})"
        reasoning_prompt = build_prompt(user_input, context_info)
        alya_response = alya_reply(reasoning_prompt)

    add_to_memory(user_input, alya_response)
    print("Alya:", alya_response)
