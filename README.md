# Question Topic Classifier

## Overview

The Question Topic Classifier is a Python-based application that automatically categorizes user questions into predefined topics. The system analyzes the content of a question and assigns it to the most relevant category using keyword-based classification.

This project is designed as a Question Management module and demonstrates text classification, API development, and modular software design.

---

## Features

* Automatic Question Categorization
* Multiple Topic Support
* REST API Integration
* Lightweight and Fast Processing
* Modular Architecture
* Easy to Extend with New Categories
* GitHub Version Control Support

---

## Supported Categories

* Technology
* Science
* Mathematics
* Sports
* History
* Politics
* Entertainment
* General Knowledge

---

## Project Structure

```text
question_topic_classifier/
│
├── app.py
├── classifier.py
├── test.py
├── requirements.txt
│
├── data/
│   └── categories.json
│
└── README.md
```

---

## Technologies Used

| Technology   | Purpose                   |
| ------------ | ------------------------- |
| Python       | Core Programming Language |
| Flask        | REST API Development      |
| JSON         | Category Storage          |
| VS Code      | Development Environment   |
| Git & GitHub | Version Control           |
| Requests     | API Testing               |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/question-topic-classifier.git
```

### Navigate to Project

```bash
cd question-topic-classifier
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Flask Server:

```bash
python app.py
```

Output:

```text
* Running on http://127.0.0.1:5000
```

---

## API Endpoint

### Classify Question

**POST**

```text
/classify
```

### Request

```json
{
  "question": "What is Artificial Intelligence?"
}
```

### Response

```json
{
  "question": "What is Artificial Intelligence?",
  "category": "Technology"
}
```

---

## Running Tests

Open another terminal and execute:

```bash
python test.py
```

---

## Sample Test Cases

### Input

```text
What is Artificial Intelligence?
```

Output:

```text
Technology
```

### Input

```text
Who won the cricket world cup?
```

Output:

```text
Sports
```

### Input

```text
Solve this algebra equation.
```

Output:

```text
Mathematics
```

### Input

```text
Who was Ashoka?
```

Output:

```text
History
```

---

## System Workflow

```text
User Question
      ↓
Question Analyzer
      ↓
Keyword Matching
      ↓
Category Scoring
      ↓
Topic Selection
      ↓
Classification Result
```

---

## Future Enhancements

* Machine Learning Based Classification
* NLP Integration
* Multi-label Classification
* Confidence Score Calculation
* Database Integration
* Admin Dashboard
* Real-Time Analytics

---

## Testing & Validation

The system was tested using questions from different domains to ensure accurate topic classification.

Tested Scenarios:

* Technology Questions
* Science Questions
* Mathematics Questions
* Sports Questions
* History Questions
* Mixed Category Questions
* Unknown Questions

The classifier successfully categorized questions into the correct topic based on keyword matching.

---

## Conclusion

The Question Topic Classifier successfully categorizes user questions into predefined topics. The system is lightweight, scalable, and easy to maintain. Its modular design allows future enhancements such as machine learning integration and advanced NLP-based classification.

---

## Author

Internship Project – Question Topic Classifier

Module: Question Management