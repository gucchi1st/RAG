// Hiển thị tên file khi chọn
function showFileName() {
  const fileInput = document.getElementById("pdf-file");
  const fileNameDiv = document.getElementById("file-name");

  if (fileInput.files.length > 0) {
    fileNameDiv.textContent = "File đã chọn: " + fileInput.files[0].name;
  } else {
    fileNameDiv.textContent = "";
  }
}


// Upload PDF
async function uploadPDF() {
  const fileInput = document.getElementById("pdf-file");
  const fileNameDiv = document.getElementById("file-name");
  const file = fileInput.files[0];

  if (!file || file.type !== "application/pdf") {
    fileNameDiv.textContent = "Vui lòng chọn đúng file PDF";
    return;
  }

  const formData = new FormData();
  formData.append("file", file);

  try {
    const res = await fetch("http://localhost:8000/upload", {
      method: "POST",
      body: formData,
    });

    const data = await res.json();

    if (res.ok) {
      fileNameDiv.textContent = "Đã upload: " + data.filename;
    } else {
      fileNameDiv.textContent = "Lỗi: " + data.error;
    }

  } catch (err) {
    fileNameDiv.textContent = "Lỗi kết nối: " + err.message;
  }
}


// Gửi câu hỏi
async function sendMessage() {
  const input = document.getElementById("user-input");
  const chatBox = document.getElementById("chat-box");
  const message = input.value.trim();
  if (!message) return;

  // Tin nhắn user
  const userMsg = document.createElement("div");
  userMsg.className = "chat-message user";
  userMsg.textContent = message;
  chatBox.appendChild(userMsg);

  chatBox.scrollTop = chatBox.scrollHeight;
  input.value = "";

  try {
    const res = await fetch("http://localhost:8000/ask", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ question: message })
    });

    const data = await res.json();

    const botMsg = document.createElement("div");
    botMsg.className = "chat-message bot";
    botMsg.textContent = data.answer || "Không có phản hồi";
    chatBox.appendChild(botMsg);

    chatBox.scrollTop = chatBox.scrollHeight;

  } catch (err) {
    const botMsg = document.createElement("div");
    botMsg.className = "chat-message bot";
    botMsg.textContent = "Lỗi kết nối: " + err.message;
    chatBox.appendChild(botMsg);

    chatBox.scrollTop = chatBox.scrollHeight;
  }
}