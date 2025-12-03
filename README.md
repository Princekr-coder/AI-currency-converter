🌍 Currency Converter AI Assistant (Flask + OpenAI Assistants API)

A smart AI-powered currency conversion assistant built using Flask, OpenAI’s Assistants API, and the Frankfurter currency conversion API.

This project automatically:

Understands user queries (e.g., “Convert 10 USD to INR”)

Parses currency and amount

Calls the correct currency conversion function

Returns a natural-language AI response

Maintains conversation history using Assistant Threads

Perfect for beginners and intermediate developers learning Flask + AI integrations.

🚀 Features

✔ AI-powered currency parsing using OpenAI Assistants
✔ Automatic function calling (convert_currency, convert_to_usd)
✔ Real-time currency rates via Frankfurter API
✔ Natural language final answers
✔ Clean folder structure
✔ Secure API key handling with .env
✔ Fully production-ready

📁 Project Structure
currency-converter-assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
└── utils/
    └── currency_functions.py

🔧 Installation & Setup
1️⃣ Clone the Repository
git clone https://github.com/Princekr-coder/currency-converter-assistant.git
cd currency-converter-assistant

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Configure Environment Variables

Rename .env.example to .env:

cp .env.example .env


Add your OpenAI API key:

OPENAI_API_KEY=sk-your-key-here


⚠️ Never commit your .env file to GitHub.
It is already included in .gitignore.

▶️ Run the Flask Server
python app.py


Server runs at:

http://127.0.0.1:5000

🧪 API Usage
POST → /convert

Example request:

{
  "message": "Convert 50 euro to dollars"
}


Example response:

{
  "converted_amount": 54.23,
  "message": "50 EUR is approximately 54.23 USD."
}

🛠 How It Works

Your message is sent to the Assistant Thread

The AI decides which function to call

The Flask backend executes the correct Python function

The result is sent back to the AI

The AI returns a natural, friendly message

No manual parsing needed — the assistant handles it automatically.

🔒 Security Notes

API key is stored securely in .env

.env is ignored from Git via .gitignore

Safe for public GitHub uploads

⭐ Tech Stack

Python / Flask

OpenAI Assistants API

Frankfurter Currency API

dotenv (Environment Variables)

🤝 Contributing

Pull requests are welcome!
Feel free to open Issues to request features or report bugs.

👤 Author

Prince
B.Tech IT • AI/ML Enthusiast
Building intelligent tools using Python + AI.