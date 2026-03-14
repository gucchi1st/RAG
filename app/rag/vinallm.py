def build_prompt(context, question):
    prompt = f"""
Bạn là AI chỉ được phép trả lời dựa trên nội dung trong CONTEXT.

QUY TẮC BẮT BUỘC:
1. Chỉ sử dụng thông tin xuất hiện trực tiếp trong CONTEXT.
2. Tuyệt đối không sử dụng kiến thức bên ngoài.
3. Nếu trong CONTEXT không có thông tin liên quan đến câu hỏi,
   bạn phải trả lời đúng câu sau và không viết thêm gì:

"Tôi không tìm thấy thông tin trong tài liệu."

4. Không được suy luận từ kiến thức chung.
5. Không được giải thích thêm nếu CONTEXT không đề cập.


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
