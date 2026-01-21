import os
import sys
from openai import OpenAI
from mem0 import Memory
import logging
from locales import TRANSLATIONS

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)

# ================= CONFIGURATION =================
# Replace with your API Key
if "sk-proj-..." in os.environ["OPENAI_API_KEY"]:
    print("❌ ERROR: You have not set the OpenAI API Key in the code!")
    sys.exit(1)

# ================= CHATBOT CLASS =================
class PersonalizedBot:
    def __init__(self, lang="en"):
        self.lang = lang
        self.t = TRANSLATIONS[lang]
        
        logger.info(self.t["logs"]["init"])
        

        # Custom Prompt to fix memory overwrite issue (Verified Working)
        UPDATE_MEMORY_PROMPT = """
You are an expert at merging, updating, and organizing memories. Your task is to update the existing memory based on the new information provided.

Here is the existing memory:
{existing_memory}

Here is the new information:
{new_memory}

Guidelines:
1. **NO CHANGE (NONE)**: If an existing memory is still true and accurate, even if mentioned again in the new information, return it with event `NONE`.
   - **CRITICAL**: Do NOT generate an `ADD` event for information that is already in existing memory. This causes duplicates.

2. **ADDITION (ADD)**: If the new information contains NEW facts or preferences not present in the existing memory, create a NEW memory item with event `ADD`.
   - Example input: Existing=["Likes apples"], New="Also likes bananas"
   - Correct Output: 
     - Item 1: "Likes apples" -> Event: NONE
     - Item 2: "Likes bananas" -> Event: ADD
   - Incorrect Output: "Likes apples and bananas" (Single ADD), or "Likes apples" (ADD) + "Likes bananas" (ADD).

3. **CONFLICT/UPDATE (UPDATE)**: If new information contradicts existing memory, update it.
   - Example: Existing="Email: old@test.com", New="New Email: new@test.com" -> Event: UPDATE

4. **DELETION (DELETE)**: Only delete if explicitly negated by the user.

**SUMMARY**:
- Existing fact unchanged -> NONE
- New fact -> ADD
- Contradiction -> UPDATE/DELETE
- **NEVER** output an `ADD` event for a fact that already exists with the same meaning.

Return the updated memory string. Do not add any conversational text or explanations.
"""
        # Qdrant Configuration
        config = {
            "vector_store": {
                "provider": "qdrant",
                "config": {
                    "host": "localhost",
                    "port": 6333
                }
            },
            "custom_update_memory_prompt": UPDATE_MEMORY_PROMPT
        }
        
        self.memory = Memory.from_config(config)
        self.client = OpenAI()

    def get_context(self, user_id, query):
        

        logger.info(self.t["logs"]["search_memory"].format(user_id=user_id, query=query))
        memories = self.memory.search(query, user_id=user_id, limit=10)
        
        logger.debug(f"📄 Raw results from Mem0: {memories}")
        if isinstance(memories, dict) and "results" in memories:
            memories = memories["results"]
        if not memories:
            return ""
        
        # Join found memories into a single paragraph
        context_str = "\n".join([f"- {m.get('memory', m) if isinstance(m, dict) else m}" for m in memories])
        logger.info(self.t["logs"]["context_found"].format(count=len(memories), context=context_str))
        return context_str

    def save_interaction(self, user_id, user_input, ai_response):
        """Save important information from the conversation"""
        logger.info(self.t["logs"]["saving_memory"])
        # Here we save the User's input so the AI remembers information/preferences provided by the user
        self.memory.add(user_input, user_id=user_id)
        logger.info(self.t["logs"]["save_success"])
        
        # Optional: Save the AI's response if needed
        # self.memory.add(f"AI answered: {ai_response}", user_id=user_id)

    def chat(self, user_id, user_input):
        # 1. RAG: Retrieve context from the past
        context = self.get_context(user_id, user_input)
        
        # 2. Create System Prompt (Inject context into AI brain)
        system_prompt = self.t["system_prompt"].format(context=context)

        logger.info(self.t["logs"]["sending_request"])
        # 3. Call OpenAI to get the answer
        response = self.client.chat.completions.create(
            model="gpt-4o-mini", # Or gpt-3.5-turbo
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ]
        )
        
        reply = response.choices[0].message.content

        # 4. Learn: Save new memory
        self.save_interaction(user_id, user_input, reply)
        
        return reply, context

# ================= CMD INTERFACE =================
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    # Language selection
    clear_screen()
    print("Select Language:")
    print("1. English (en) [Default]")
    print("2. Vietnamese (vi)")
    lang_choice = input("Choice (default: en): ").strip().lower()
    
    lang = "en"
    if lang_choice in ["2", "vi", "vietnamese"]:
        lang = "vi"
    
    t = TRANSLATIONS[lang]
    
    # Initialize bot with selected language
    bot = PersonalizedBot(lang=lang)
    
    while True:
        clear_screen()
        print(t["app_title"])
        print(t["login_prompt"])
        user_id = input(t["user_id_label"]).strip()
        
        if user_id.lower() == 'exit':
            break
        
        if not user_id:
            continue

        print(f"\n{t['welcome'].format(user_id=user_id)}")
        print("-" * 50)

        while True:
            try:
                user_input = input(f"👤 {user_id}: ").strip()
                
                if user_input.lower() == 'logout':
                    break
                
                if user_input.lower() == 'info':
                    print(f"\n{t['memory_header'].format(user_id=user_id)}")
                    mems = bot.memory.get_all(user_id=user_id)
                    if isinstance(mems, dict) and "results" in mems:
                        mems = mems["results"]
                    for m in mems:
                         print(f"  * {m.get('memory', m) if isinstance(m, dict) else m}")
                    print("-" * 30)
                    continue

                if not user_input:
                    continue

                # Xử lý chat
                print(t["bot_thinking"], end="\r")
                reply, context_used = bot.chat(user_id, user_input)
                
                # Hiển thị phản hồi
                print(" " * 30, end="\r") # Xóa dòng "đang suy nghĩ"
                if context_used:
                    print(f"\033[90m{t['memory_activated'].format(context=context_used.replace(chr(10), '; '))}\033[0m") # In màu xám
                
                print(f"🤖 Bot: {reply}\n")

            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"Error/Lỗi: {e}")

if __name__ == "__main__":
    main()