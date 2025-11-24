
# 🧠 PatenIQ – Intelligent Patent Search & Highlight Engine

### *A fast, semantic, entity-aware patent search engine powered by Elasticsearch + FastAPI + Streamlit.*

---

## 🚀 Overview

**PatentIQ** is a high-performance patent search system built on top of:

* **Elasticsearch** (index + full text search)
* **FastAPI** (backend search API)
* **Streamlit** (frontend UI)

The system ingests a cleaned dataset of **~7,500 patents**, indexes them into Elasticsearch, and provides:

* 🔍 **Ultra-fast keyword search**
* ✨ **Automatic keyword highlighting** in abstract / claims / description
* 📄 **Full patent detail view**
* ⚡ **Modern backend + frontend interface**

The system is modular and extensible — future additions include vector search, PDF rendering with highlighted entities, and embedding-based semantic retrieval.

---

## 🏗️ Project Architecture

```
PatentIQ/
│
├── backend/
│   ├── main.py              # FastAPI search endpoint
│   ├── index_data.py        # Script to index CSV data into Elasticsearch
│   └── requirements.txt     # Backend Python dependencies
│
├── frontend/
│   ├── app.py               # Streamlit UI
│   └── requirements.txt     # Frontend dependencies
│
├── data/
│   └── patent_data_cleaned_7500.csv   # Cleaned + processed patent dataset
│
├── README.md
```

---

## 🔧 Features

### 🔍 **1. Patent Search API (FastAPI)**

* Full text search across **Title, Abstract, Claims, Description**
* Query boosting with Elasticsearch
* Clean JSON response returned to the frontend

### 🌐 **2. Streamlit UI**

* Search bar + results list
* Expandable sections for claims & descriptions
* `<mark>`-based **keyword highlighting**
* Responsive layout & clean UI

### 📦 **3. Elasticsearch Indexing**

* Automatic mapping creation
* Efficient bulk indexing of ~7.5k documents
* Analyzers for improved recall + precision

---

## 🧩 Tech Stack

### **Backend**

* Python
* FastAPI
* Elasticsearch Python Client
* Uvicorn

### **Frontend**

* Streamlit
* Requests

### **Search Engine**

* Elasticsearch 9.x
* Standard + English analyzers
* Custom field mappings

---

## ⚙️ Installation & Setup

### **1. Clone the repository**

```bash
git clone https://github.com/<your-username>/PatenIQ.git
cd PatentIQ
```

### **2. Start Elasticsearch**

Navigate to your ES installation and run:

```bash
cd elasticsearch-9.2.1/bin
.\elasticsearch.bat
```

Wait until you see:

```
Cluster health: GREEN
```

### **3. Create Python virtual env (conda or venv)**

```bash
conda create -p venv python=3.10 -y
conda activate ./venv
```

### **4. Install backend dependencies**

```bash
cd backend
pip install -r requirements.txt
```

### **5. Index the dataset**

```bash
python index_data.py
```

You should see:

```
Indexed 7500 patents successfully.
```

### **6. Start backend server**

```bash
uvicorn main:app --reload
```

Backend now runs at:
➡️ [http://127.0.0.1:8000/search?q=your_query](http://127.0.0.1:8000/search?q=your_query)

### **7. Start Streamlit frontend**

```bash
cd ../frontend
streamlit run app.py
```

UI opens at:
➡️ [http://localhost:8501](http://localhost:8501)

---



## 🖥️ UI Screenshot

<p align="center">
  <img src="images/home.png" width="700">
</p>


```
🔎 Search Interface  
📄 Patent detail popup  
✨ Highlighted keywords  
```

---

## 📚 Dataset

* **Filename:** `patent_data_cleaned_7500.csv`
* **Rows:** 7,500
* **Fields:**

  * `Patent ID`
  * `Title`
  * `Assignee`
  * `Priority Date`
  * `Publication Date`
  * `Abstract`
  * `Claims`
  * `Description`

Dataset is preprocessed & cleaned from the original 7,200-row file.

---

## 🛠️ Future Enhancements

* 📄 **PDF Viewer + Highlighted Entities**
* 🧠 **Semantic Search with Sentence Transformers**
* ⚡ **Hybrid BM25 + Vector Search**
* 🔗 **NER-based filtering (Inventors, Companies, Tech Domains)**
* 🌐 **Deploy to Azure / AWS**




## ⭐ Support

If this project helped you, consider giving the repo a **star ⭐**!

