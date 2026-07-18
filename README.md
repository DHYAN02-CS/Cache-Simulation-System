# 🖥️ Cache Simulation System

A Python-based **Cache Simulation System** that demonstrates how different cache replacement algorithms work. The project provides a backend API for cache simulation and a simple frontend interface to visualize and test cache operations.

---

## 📌 Features

- 🚀 Simulates different cache replacement algorithms
- 📊 Generates cache hit and miss statistics
- ⚡ FastAPI-powered backend
- 🌐 Simple HTML frontend
- 🧪 API testing support
- 📂 Modular project structure
- 🔄 Easy to extend with new cache algorithms

---

## 📁 Project Structure

```
Cache-Simulation-System/
│
├── backend/
│   ├── __pycache__/
│   ├── __init__.py
│   ├── algorithms.py      # Cache replacement algorithms
│   ├── dataset.py         # Dataset generation/processing
│   ├── main.py            # FastAPI application
│   ├── requirements.txt   # Python dependencies
│   ├── run_smoke.py       # Smoke tests
│   └── test_api.py        # API test cases
│
├── frontend/
│   └── index.html         # User Interface
│
└── README.md
```

---

## 🛠️ Technologies Used

- Python 3.x
- FastAPI
- HTML5
- CSS3
- JavaScript
- Uvicorn

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/cache-simulation-system.git
```

### 2. Navigate to the Project

```bash
cd cache-simulation-system
```

### 3. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

---

## ▶️ Running the Project

### Start the Backend

```bash
cd backend

uvicorn main:app --reload
```

The backend will start at:

```
http://127.0.0.1:8000
```

---

### Open the Frontend

Simply open:

```
frontend/index.html
```

in your web browser.

---

## 📡 API Documentation

FastAPI automatically generates API documentation.

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## 🧪 Running Tests

Run smoke tests:

```bash
python run_smoke.py
```

Run API tests:

```bash
python test_api.py
```

---

## 📊 Cache Algorithms

The simulator is designed to support multiple cache replacement strategies such as:

- FIFO (First In First Out)
- LRU (Least Recently Used)
- LFU (Least Frequently Used)
- Random Replacement
- Custom algorithms (extendable)

> *(Algorithms available depend on the implementation inside `algorithms.py`.)*

---

## 📈 Output

The simulator provides:

- Cache Hits
- Cache Misses
- Hit Ratio
- Miss Ratio
- Cache State Visualization

---

## 📚 Learning Objectives

This project helps understand:

- Cache Memory Concepts
- Cache Replacement Policies
- Performance Analysis
- API Development with FastAPI
- Frontend-Backend Integration

---

## 🚀 Future Improvements

- Interactive dashboard
- Performance graphs
- Multiple cache levels (L1, L2, L3)
- Upload custom datasets
- Export simulation results
- Additional cache replacement algorithms

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push the branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Developed as part of a **Cache Simulation System** project to demonstrate cache replacement algorithms and their performance analysis.

⭐ If you found this project helpful, don't forget to star the repository!
