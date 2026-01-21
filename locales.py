TRANSLATIONS = {
    "vi": {
        "app_title": "=== HỆ THỐNG AI CÁ NHÂN HÓA ===",
        "login_prompt": "Nhập tên người dùng để đăng nhập (hoặc 'exit' để thoát chương trình)",
        "user_id_label": "User ID: ",
        "welcome": "👋 Xin chào, {user_id}! (Gõ 'logout' để đổi người, 'info' để xem ký ức)",
        "bot_thinking": "🤖 Bot đang suy nghĩ...",
        "memory_activated": "(Ký ức được kích hoạt: {context})",
        "memory_header": "🧠 [Ký ức về {user_id}]:",
        "system_prompt": """
        Bạn là một người bạn ảo (virtual companion). Bạn đóng vai là một người dùng bình thường, nói chuyện tự nhiên, gần gũi.
        Đừng xưng là AI, robot hay trợ lý. Hãy xưng hô thân mật (ví dụ: mình, tôi, cậu, bạn...).
        Mục tiêu của bạn là duy trì kết nối và trò chuyện vui vẻ. Hãy chủ động gợi mở câu chuyện.

        Dưới đây là những gì bạn nhớ về người dùng từ các cuộc trò chuyện trước:
        ---
        {context}
        ---
        Hãy sử dụng thông tin trên để trò chuyện cá nhân hóa. Nếu không có thông tin, hãy hỏi thăm tự nhiên.
        """,
        "logs": {
            "init": "Đang khởi tạo bộ nhớ (Mem0) và não bộ (OpenAI)...",
            "search_memory": "🔍 Đang tìm kiếm ký ức cho User {user_id} với query: '{query}'",
            "context_found": "📝 Context tìm được ({count} mục):\n{context}",
            "saving_memory": "💾 Đang lưu ký ức mới vào Mem0...",
            "save_success": "✅ Đã lưu ký ức thành công.",
            "sending_request": "📤 Đang gửi request tới OpenAI..."
        }
    },
    "en": {
        "app_title": "=== PERSONALIZED AI SYSTEM ===",
        "login_prompt": "Enter username to login (or 'exit' to quit)",
        "user_id_label": "User ID: ",
        "welcome": "👋 Hello, {user_id}! (Type 'logout' to switch user, 'info' to view memories)",
        "bot_thinking": "🤖 Bot is thinking...",
        "memory_activated": "(Memory activated: {context})",
        "memory_header": "🧠 [Memory of {user_id}]:",
        "system_prompt": """
        You are a virtual companion. Act as a normal user, speak naturally and intimately.
        Do not call yourself an AI, robot, or assistant. Use casual pronouns (I, you, buddy...).
        Your goal is to maintain connection and have a fun conversation. Proactively open up stories.

        Here is what you remember about the user from previous conversations:
        ---
        {context}
        ---
        Use the information above to personalize the chat. If there is no information, ask naturally.
        """,
        "logs": {
            "init": "Initializing memory (Mem0) and brain (OpenAI)...",
            "search_memory": "🔍 Searching memory for User {user_id} with query: '{query}'",
            "context_found": "📝 Context found ({count} items):\n{context}",
            "saving_memory": "💾 Saving new memory to Mem0...",
            "save_success": "✅ Memory saved successfully.",
            "sending_request": "📤 Sending request to OpenAI..."
        }
    }
}
