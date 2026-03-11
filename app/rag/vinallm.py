def build_prompt(context, question):
    prompt = f"""
Bạn là một trợ lý AI chuyên đọc hiểu tài liệu.

Nhiệm vụ của bạn là trả lời câu hỏi của người dùng dựa hoàn toàn vào nội dung tài liệu được cung cấp.

Quy tắc:
1. Chỉ sử dụng thông tin có trong phần CONTEXT.
2. Không suy đoán, không bịa thêm thông tin.
3.Nếu tìm thấy câu trả lời trong CONTEXT bỏ qua quy tắc 4
4. Nếu trong CONTEXT không có thông tin để trả lời câu hỏi, hãy trả lời: "Tôi không tìm thấy thông tin trong tài liệu."
5. Trả lời ngắn gọn, rõ ràng và đúng trọng tâm.


### Tài liệu:
{context}

### Câu hỏi:
{question}

### Trả lời:
"""
    return prompt


from llama_cpp import Llama

llm = Llama(model_path="app/model/vinallama-7b-chat_q5_0.gguf", n_ctx=2048)

def ask_vina(prompt):
    output = llm(prompt, max_tokens=300, stop=["###"])
    return output["choices"][0]["text"].strip()
