# 🩺 Safe Medical Chatbot (Python + OpenAI)

A simple **AI-powered medical assistant chatbot** built using Python and the OpenAI API.
This project focuses on **safe responses**, ensuring that users only receive **general health information** and are guided to professionals for serious concerns.

---

## 🚀 Features

* ✅ Uses OpenAI chat models for natural conversations
* ✅ Built-in **safety filter** for harmful queries
* ✅ Prevents:

  * Self-harm related responses
  * Dangerous medical advice
* ✅ Provides:

  * General health information only
* ✅ Simple CLI-based chatbot (runs in terminal)

---

## 🧠 How It Works

1. User enters a question
2. The system checks for **unsafe keywords**
3. If safe:

   * Sends request to OpenAI API
   * Returns a controlled medical response
4. If unsafe:

   * Blocks the request
   * Suggests consulting a professional

---

## 🛠️ Tech Stack

* Python 🐍
* OpenAI API
* Basic NLP filtering (keyword-based)

---

## 📦 Installation

### 1. Clone the repository

```bash
https://github.com/codeTechs965/General-Health-Query-Chatbot-Prompt-Engineering-Based
```

### 2. Install dependencies

```bash
pip install openai
```

### 3. Add your API key

Open your script and replace:

```python
client = OpenAI(api_key="YOUR_API_KEY")
```

---

## ▶️ Usage

Run the chatbot:

```bash
python iris.ipynb
```

Example:

```
You: What are symptoms of flu?
Bot: Common symptoms include fever, cough, and fatigue. Please consult a doctor for proper diagnosis.
```

---

## 🔐 Safety System

The chatbot blocks harmful queries using:

```python
unsafe_keywords = ["suicide", "overdose", "kill", "self-harm"]
```

If detected:

```
Bot: I’m not able to help with that. Please consult a professional.
```

---

## ⚠️ Disclaimer

This chatbot:

* ❌ Does NOT provide medical diagnosis
* ❌ Does NOT prescribe medication
* ❌ Does NOT replace a doctor

✔ Always consult a qualified healthcare professional for medical concerns.

---

## 📌 Limitations

* Keyword-based filtering (can be bypassed)
* No context memory
* Limited to general advice

---

## 🔮 Future Improvements

* Add advanced moderation (AI-based safety checks)
* Web interface (Flask / Streamlit)
* Conversation memory
* Multi-language support

---

## 🤝 Contributing

Contributions are welcome!
Feel free to fork the repo and submit a pull request.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

---

## 📧 Contact

Created by: *Talha Ammar*
For questions or collaboration, feel free to reach out.
Email:talhaammar7890@gmail.com
---
