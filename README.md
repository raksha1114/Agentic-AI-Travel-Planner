# ✈️ Agentic AI Travel Planner

An AI-powered travel planning application that generates personalized travel itineraries by combining flight recommendations, hotel suggestions, weather forecasts, tourist attractions, and budget estimation into a single smart travel plan.

Built using **Python, LangChain, Groq LLM, Streamlit, and Agentic AI concepts**.

---

## 🚀 Features

- 🤖 AI-powered travel itinerary generation
- ✈️ Flight recommendation and selection
- 🏨 Hotel recommendation with amenities
- 🌤 Weather forecast integration
- 📍 Tourist attraction recommendations
- 📅 Day-wise itinerary planning
- 💰 Budget estimation and cost breakdown
- 🎯 Personalized travel recommendations
- ⚡ Fast response generation using Groq LLM
- 🎨 Interactive Streamlit dashboard

---

## 🛠️ Tech Stack

| Category | Technologies |
|-----------|-------------|
| Programming Language | Python |
| AI Framework | LangChain |
| LLM | Groq (Llama 3.1 8B Instant) |
| Frontend | Streamlit |
| Data Storage | JSON |
| Weather API | Open-Meteo |
| Environment Management | Python Virtual Environment |

---

## 📂 Project Structure

```text
agentic-ai-travel-planner/
│
├── app/
│   ├── agents/
│   │   └── travel_agent.py
│   │
│   ├── services/
│   │   └── itinerary_service.py
│   │
│   ├── tools/
│   │   ├── flight_tool.py
│   │   ├── hotel_tool.py
│   │   ├── places_tool.py
│   │   ├── weather_tool.py
│   │   └── budget_tool.py
│   │
│   ├── data/
│   │   ├── flights.json
│   │   ├── hotels.json
│   │   └── places.json
│   │
│   └── ui/
│       └── streamlit_app.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/agentic-ai-travel-planner.git

cd agentic-ai-travel-planner
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## ▶️ Run the Application

```bash
python -m streamlit run app/ui/streamlit_app.py
```

---

## 🔄 Workflow

1. User selects source city and destination city.
2. User specifies trip duration and travel preferences.
3. AI agent extracts travel requirements.
4. Flight recommendation module selects the best flight.
5. Hotel recommendation module suggests accommodations.
6. Weather service retrieves forecast information.
7. Attraction recommendation module suggests popular places.
8. Budget estimator calculates total trip cost.
9. AI generates a complete day-wise itinerary.
10. Results are displayed through the Streamlit interface.

---

## 📊 Sample Output

```text
Destination: Goa
Duration: 5 Days

Flight:
IndiGo - ₹5356

Hotel:
Royal Heritage
5 Star
₹1232 per night

Weather:
Sunny - 30°C

Day 1:
Baga Beach, Aguada Fort

Day 2:
Calangute Beach, Basilica of Bom Jesus

Estimated Budget:
₹18,500
```

---

## 🎯 Key Highlights

- Agentic AI-based travel planning workflow
- Modular and scalable architecture
- Weather-aware travel recommendations
- Dynamic itinerary generation
- Personalized travel experience
- Interactive and responsive UI

---

## 🔮 Future Enhancements

- Google Maps Integration
- Live Flight APIs
- Live Hotel APIs
- Restaurant Recommendations
- Multi-City Trip Planning
- PDF Itinerary Export
- User Authentication
- Travel History Tracking

---

## 👨‍💻 Author

**Raksha H M**

Artificial Intelligence & Machine Learning Enthusiast

---

## 📜 License

This project is developed for educational, research, and portfolio purposes.
