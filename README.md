# AI Screen Builder

Transform natural language descriptions into beautiful, functional UI components with AI-powered screen generation.

## Features

- 🎨 Generate UI components from natural language descriptions
- 🖥️ Real-time preview of generated components
- 🎚️ Customize and fine-tune generated components
- 🎨 Theme support with light/dark mode
- 🔄 Responsive design for all screen sizes

## Prerequisites

- Node.js 16+ and npm 8+
- Python 3.9+
- Git

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/himanshunagapure/AI_Screen_Builder.git
   cd AI_Screen_Builder
   ```

2. **Set up the backend**
   ```bash
   # Navigate to backend directory
   cd backend
   
   # Create and activate virtual environment (Linux/macOS)
   python -m venv venv
   source venv/bin/activate
   
   # Install Python dependencies
   pip install -r ../requirements.txt
   
   # Set up environment variables
   cp env.example .env
   # Edit .env with your API keys and configurations
   ```

3. **Set up the frontend**
   ```bash
   # Navigate to frontend directory
   cd ../frontend-ng
   
   # Install Node.js dependencies
   npm install
   ```

## Running the Application

1. **Start the backend server**
   ```bash
   # From the backend directory
   cd backend
   uvicorn main:app --reload
   ```
   The backend will be available at `http://localhost:8000`

2. **Start the frontend development server**
   ```bash
   # From the frontend directory
   cd frontend-ng
   ng serve
   ```
   The frontend will be available at `http://localhost:4200`

## Project Structure

- `/backend` - FastAPI backend server
  - `main.py` - Main application entry point
  - `services/` - AI processing and component generation logic
  - `models/` - Data models and schemas
  - `.env` - Environment configuration (copy from env.example)

- `/frontend-ng` - Angular frontend application
  - `src/app/` - Angular components and services
  - `src/assets/` - Static assets
  - `src/environments/` - Environment configurations

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For support, please open an issue in the GitHub repository.

---

For detailed technical documentation, please see [DETAILED_README.md](DETAILED_README.md)
