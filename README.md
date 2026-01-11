# RentDirect Nigeria - Backend API

**Connect property owners with renters directly, eliminating agent fees.**

## 🎯 Project Overview

RentDirect is a rental platform for Lagos and Abuja that enables direct connection between property owners and renters, removing the need for expensive agent fees.

## 🛠️ Tech Stack

- **Backend Framework:** FastAPI (Python 3.12)
- **Database:** PostgreSQL 16
- **Containerization:** Docker
- **Deployment:** AWS (Terraform + EKS)
- **CI/CD:** GitHub Actions
- **Monitoring:** Prometheus + Grafana
- **Security:** DevSecOps practices integrated

## 📋 Features

- Property listing management
- RESTful API endpoints
- Health check monitoring
- JSON API responses
- Database persistence

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- PostgreSQL 16
- Docker (for containerized deployment)

### Local Development
```bash
# Clone repository
git clone https://github.com/YOUR-USERNAME/rentdirect-nigeria.git
cd rentdirect-nigeria/rentdirect-backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run API server
uvicorn main:app --reload
```

### Docker Deployment
```bash
# Build image
docker build -t rentdirect-backend .

# Run container
docker run -p 8000:8000 rentdirect-backend
```

## 📚 API Endpoints

- `GET /` - Welcome message
- `GET /health` - Health check with database status
- `GET /properties` - List all properties

## 🔐 Security

- Environment variables for sensitive data
- Input validation
- SQL injection prevention
- Container security best practices
- Non-root container execution

## 🏗️ Project Structure
```
rentdirect-backend/
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── Dockerfile          # Container definition
├── .gitignore          # Git ignore rules
└── README.md           # This file
```

## 👨‍💻 Author

**Donald** - DevOps Engineer
- Pursuing MSc in Cyber-Physical and IoT Systems (Northeastern University)
- Senior Database Engineer at Pretact Systems
- Specialization: DevSecOps, Infrastructure as Code, Container Orchestration

## 📄 License

This project is for educational and portfolio purposes.

## 🔗 Links

- [Live Demo](#) (Coming soon - AWS deployment)
- [Documentation](http://localhost:8000/docs- [Portfolio](YOUR-PORTFOLIO-LINK)
