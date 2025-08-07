# BillingMate - AI-Powered Invoice Generator

BillingMate is a web application that generates professional invoices using AI to create detailed business descriptions and payment terms. The application uses the Gemini AI API to generate context-aware invoice content and creates downloadable PDF invoices.

## Features

- AI-powered invoice content generation
- PDF invoice generation with professional formatting
- Real-time PDF preview
- Downloadable invoices
- Responsive web interface

## Installation

1. Clone the repository
2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
   - Create a `.env` file in the project root
   - Add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

## Usage

1. Start the Flask server:
```bash
python app.py
```

2. Open your browser and navigate to `http://127.0.0.1:5000`

3. Fill in the invoice details:
   - Enter the customer name
   - Enter the bill amount
   - Click "Generate Invoice"

4. The generated invoice will:
   - Appear in the preview pane
   - Be available for download as PDF

## Project Structure

```
BillingMate/
├── app.py              # Main Flask application
├── generate_pdf.py     # PDF generation logic
├── requirements.txt    # Project dependencies
├── .env               # Environment variables (not in version control)
└── templates/
    └── index.html     # Web interface template
```

## Dependencies

- Flask: Web framework
- ReportLab: PDF generation
- python-dotenv: Environment variable management
- requests: HTTP client for AI API
- markdown: Markdown parsing for AI-generated content

## Security Notes

- Never commit your `.env` file containing the API key
- Keep your API key secure and private
- Regularly rotate your API keys as per security best practices

## Development

To contribute to this project:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source.
