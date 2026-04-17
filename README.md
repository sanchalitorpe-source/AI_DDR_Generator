# AI DDR Generator

## 📌 Overview

AI DDR Generator is a Python-based project that converts inspection and thermal PDF reports into a structured **DDR (Detailed Diagnostic Report)** using AI.

The system extracts text and images from input PDFs, processes the data using a language model, and generates a clean, client-ready report.

---

## 🚀 Features

* 📄 Extracts text from inspection and thermal PDFs
* 🖼️ Extracts and organizes images
* 🧠 Uses AI to structure and merge data
* 📊 Generates a detailed DDR report in Markdown format
* ⚙️ Modular pipeline (easy to extend or modify)

---

## 🛠️ Tech Stack

* Python
* PyMuPDF (fitz)
* Ollama (Local LLM - llama3)
* Markdown

---

## 📂 Project Structure

```
AI_DDR_Generator/
│
├── data/
│   ├── Sample_Report.pdf
│   ├── Thermal_Images.pdf
│
├── output/
│   ├── final_ddr.md
│   └── images/
│
├── src/
│   ├── extract_text.py
│   ├── extract_images.py
│   ├── process_data.py
│   ├── generate_ddr.py
│   └── utils.py
│
├── prompts/
│   ├── extraction_prompt.txt
│   ├── merge_prompt.txt
│   └── ddr_prompt.txt
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1. Clone Repository

```
git clone https://github.com/sanchalitorpe-source/AI_DDR_Generator.git
cd AI_DDR_Generator
```

---

### 2. Install Dependencies

```
pip install -r requirements.txt
```

---

### 3. Install and Setup Ollama

Download Ollama from: https://ollama.com/download

Pull the model:

```
ollama pull llama3
```

---

### 4. Run the Project

```
python main.py
```

---

## 📤 Output

Final DDR Report:

```
output/final_ddr.md
```

---

## ⚠️ Limitations

* Output quality depends on local LLM performance
* Image-to-text mapping is approximate
* Processing large PDFs may take time

---

## 🔮 Future Improvements

* Add Streamlit UI for file upload
* Improve report formatting (PDF export)
* Integrate OCR for scanned documents
* Support cloud-based LLMs for better accuracy

---

## 🧠 Key Design Decisions

* Modular pipeline for scalability
* Chunking large text for better LLM processing
* Model-agnostic design (can switch between OpenAI & Ollama)

---

## 👤 Author

* Sanchali Torpe

---

## 📜 License

This project is for educational purposes.
