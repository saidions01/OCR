#  OCR with LLaMA and Lightweight Vision Models (Ollama)

This project uses **LLaMA-based vision models** via the `Ollama` platform to perform OCR and analyze the content of images such as receipts, documents, tickets, or handwritten notes — all locally and privately, without the need for external APIs.

##  Features
- ✅ Image-to-text OCR extraction
- ✅ Lightweight model support (e.g., `llava-phi3`)
- ✅ Fully offline inference with Ollama
- ✅ Extendable text + image prompt handling
- ✅ Cross-platform (Windows, macOS, Linux)

---

##  Requirements

- [Python 3.10+](https://www.python.org/downloads/)
- [Ollama](https://ollama.com/download) installed and running
- At least 4GB of free RAM (or more for larger models)

Install required Python libraries:

```bash
pip install ollama pandas pillow
