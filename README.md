# AI Learning Course for Experienced Developers

This repository contains a comprehensive 8-week AI learning course designed specifically for experienced developers with backgrounds in .NET, Node.js, React, and similar technologies.

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- Git
- AMD GPU (optional, for accelerated AI training)

### Setup Instructions

1. **Clone this repository**
   ```bash
   git clone <your-repo-url>
   cd ai-lab
   ```

2. **Start the AI development environment**
   ```bash
   docker-compose up -d
   ```

3. **Access Jupyter Lab**
   - Open your browser to `http://localhost:8888`
   - Enter the password: `ai-developer-2024`

4. **Start learning with Week 1**
   - Open `Week1_Python_for_Developers.ipynb`
   - Follow the interactive exercises

## 📚 Course Structure

### Week 1: Python for Developers
- Python syntax vs JavaScript/C#
- Data structures and algorithms
- NumPy and Pandas basics
- Database connections

### Week 2: AI Fundamentals & Mathematics
- Linear algebra and calculus
- Statistics and probability
- Machine learning basics

### Week 3: Data Science with Python
- Data cleaning and preprocessing
- Exploratory data analysis
- Visualization with Matplotlib/Seaborn

### Week 4: Machine Learning
- Supervised learning algorithms
- Model evaluation and validation
- Scikit-learn deep dive

### Week 5: Deep Learning with PyTorch
- Neural networks fundamentals
- Building models with PyTorch
- GPU acceleration with ROCm

### Week 6: Computer Vision
- Image processing
- Convolutional neural networks
- Object detection and classification

### Week 7: Natural Language Processing
- Text processing and tokenization
- Transformer models
- Building chatbots and text generators

### Week 8: Production AI & Integration
- Model deployment
- API development with FastAPI
- Integrating AI into web applications

## 🛠️ Development Environment

This course uses a containerized environment with:
- **Python 3.12** with ROCm PyTorch for GPU acceleration
- **Jupyter Lab** for interactive development
- **Essential libraries**: NumPy, Pandas, Scikit-learn, PyTorch, Matplotlib
- **AMD GPU support** for accelerated AI training

## 📊 Progress Tracking

Track your learning progress with the built-in system:

```bash
python progress_tracker.py
```

Features:
- Weekly progress updates
- Skill acquisition tracking
- Project completion milestones
- GitHub synchronization

## 🔧 Troubleshooting

### Docker Issues
If you encounter build errors:
```bash
# Clean up Docker
docker system prune -a
docker-compose build --no-cache
docker-compose up -d
```

### Jupyter Access
- Default password: `ai-developer-2024`
- If password doesn't work, check the container logs: `docker-compose logs jupyter`

## 📁 Project Structure

```
ai-lab/
├── docker-compose.yml          # Docker services configuration
├── Dockerfile                  # Custom PyTorch image
├── AI_Course_Outline.md        # Complete course curriculum
├── Week1_Python_for_Developers.ipynb  # Week 1 materials
├── progress_tracker.json       # Progress data
├── progress_tracker.py         # Progress management script
└── README.md                   # This file
```

## 🤝 Contributing

This course is designed to be self-paced. Feel free to:
- Modify exercises to match your learning style
- Add your own projects and examples
- Share improvements via pull requests

## 📞 Support

- **Issues**: Open GitHub issues for technical problems
- **Discussions**: Use GitHub discussions for course-related questions
- **Progress**: Use the built-in progress tracker to monitor your journey

## 🎯 Learning Outcomes

By the end of this course, you'll be able to:
- Build and deploy AI models in production
- Integrate AI capabilities into web applications
- Understand and implement modern AI algorithms
- Use Python effectively for data science and AI
- Deploy AI models with proper APIs and scaling

---

**Happy Learning!** 🚀

*Designed for developers who want to add AI to their existing skill set.*