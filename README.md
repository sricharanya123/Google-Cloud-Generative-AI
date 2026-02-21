# 🌐 Google Cloud Generative AI

A Generative AI application built using Python and Google Cloud services.  
This project demonstrates how to integrate and test Generative AI models locally using Google Cloud APIs or Vertex AI.

---

## 📌 Project Overview

This repository showcases a simple Generative AI application that:

- Connects to Google Cloud AI services
- Tests generative models
- Runs locally for experimentation
- Provides structured code for further extension

This project can be used as a base template for AI-powered applications.

---

## 🚀 Features

- Generative AI model integration
- Google Cloud API usage
- Local testing setup
- Clean Python structure
- Ready for deployment
- Extendable architecture

---

## 🛠️ Tech Stack

| Technology     | Purpose                    |
|---------------|----------------------------|
| Python        | Core Programming Language  |
| Flask         | Web Framework (Optional)   |
| Google Cloud  | AI & Cloud Services        |
| Vertex AI     | Model Hosting              |
| Git           | Version Control            |
| GitHub        | Repository Hosting         |

---

## 📂 Project Structure

```
Google-Cloud-Generative-AI/
│
├── app.py
├── test_models.py
├── requirements.txt
├── .env (not committed)
├── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/sricharanya123/Google-Cloud-Generative-AI.git
cd Google-Cloud-Generative-AI
```

### 2️⃣ Create Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```
GOOGLE_API_KEY=your_api_key_here
PROJECT_ID=your_project_id
```

⚠️ Never upload your `.env` file to GitHub.

---

## ▶️ Running the Application

```bash
python app.py
```

To test models:

```bash
python test_models.py
```

If using Flask, open:

```
http://localhost:5000
```

---

## 🧪 Example Usage

```python
prompt = "Explain Generative AI in simple terms."
response = model.generate_content(prompt)
print(response.text)
```

---

## 🔐 Google Cloud Setup

1. Create a Google Cloud Project
2. Enable Vertex AI API
3. Generate API Key
4. Set up authentication
5. Add credentials to `.env`

---

## 📈 Future Improvements

- Add frontend UI
- Add chat-based interface
- Deploy on Google Cloud Run
- Add authentication
- Store responses in database
- Add logging & monitoring

---

## 🚀 Deployment (Optional)

Deploy using Cloud Run:

```bash
gcloud run deploy
```

Or use Docker containerization.

---

## 🤝 Contributing

1. Fork the repository  
2. Create a new branch  
3. Commit your changes  
4. Push and open a Pull Request  

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Maintained by **Sricharanya**

If you find this project useful, consider giving it a ⭐ on GitHub.
