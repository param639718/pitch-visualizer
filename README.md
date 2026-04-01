# 🎨 The Pitch Visualizer: From Words to Storyboard 🖼️

**The Pitch Visualizer** is an AI-powered service designed to bridge the gap between narrative storytelling and visual presentation. It automates the creative bottleneck of manually designing storyboards by using advanced Natural Language Processing (NLP) and Text-to-Image AI models.

---

## 🌟 Vision & Context
Sales pitches and customer success stories are most effective when they are visual. However, creating a storyboard is time-consuming. This tool allows anyone to paste a narrative and instantly receive a multi-panel visual sequence that brings the story to life.

## 🚀 Core Features
- **Narrative Segmentation:** Uses `NLTK` to intelligently break down long paragraphs into logical, scene-based segments.
- **LLM-Powered Prompt Refinement:** Uses the `Mistral-7B-Instruct` model to transform simple sentences into highly descriptive, cinematic prompts (The "Wow" Factor).
- **High-Fidelity Image Generation:** Integrated with `Stable Diffusion XL (SDXL 1.0)` via Hugging Face Inference API for professional-grade 1024x1024 visuals.
- **Dynamic Storyboard UI:** A clean, responsive Flask-based web interface that presents images in a comic-book style grid.

---

## 🛠️ Technical Stack
| Component | Technology |
| :--- | :--- |
| **Backend** | Python (Flask) |
| **NLP / Tokenization** | NLTK (Natural Language Toolkit) |
| **LLM (Prompts)** | Mistral-7B-Instruct-v0.1 |
| **Image Generation** | Stable Diffusion XL 1.0 |
| **Frontend** | HTML5, CSS3 (Jinja2 Templates) |

---

## 📦 Installation & Setup

Follow these steps to run the project locally on VS Code:

### 1. Prerequisites
Ensure you have Python 3.10+ installed and a **Hugging Face API Token**. You can get one for free at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens).

### 2. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/The-Pitch-Visualizer.git](https://github.com/YOUR_USERNAME/The-Pitch-Visualizer.git)
cd The-Pitch-Visualizer