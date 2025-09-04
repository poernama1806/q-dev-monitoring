# Q Developer Monitoring Suite

A comprehensive analytics and dashboard solution for AWS Q Developer usage monitoring.

## Project Structure

```
q-dev-monitoring/
├── analytics/              # Data collection and analysis
│   └── query_user_messages.py
├── dashboard/              # Web dashboard (in development)
│   ├── frontend/           # React/Vue.js dashboard UI
│   ├── backend/            # API and data processing
│   └── infrastructure/     # AWS infrastructure as code
├── docs/                   # Documentation
│   ├── README.md           # Detailed analytics documentation
│   ├── API.md              # API reference
│   ├── INSTALL.md          # Installation guide
│   ├── EXAMPLES.md         # Usage examples
│   ├── DISCLAIMER.md       # Legal disclaimer
│   └── LICENSE             # MIT License
├── shared/                 # Common utilities and libraries
└── venv/                   # Python virtual environment
```

## Components

### 📊 Analytics (Available)
Query and analyze Q Developer user message statistics with username resolution from IAM Identity Center.

**Quick Start:**
```bash
cd analytics
python3 query_user_messages.py
```

### 🎯 Dashboard (In Development)
Web-based dashboard for visualizing Q Developer analytics with real-time insights.

**Status:** Feature branch `feature/dashboard` - Coming soon!

## Getting Started

1. **Clone the repository:**
   ```bash
   git clone https://github.com/poernama1806/q-dev-monitoring.git
   cd q-dev-monitoring
   ```

2. **Set up analytics:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install boto3
   cd analytics
   python3 query_user_messages.py
   ```

3. **View documentation:**
   See [docs/README.md](docs/README.md) for detailed analytics documentation.

## Development

- **Main branch:** Stable releases
- **Feature branches:** Active development
- **Current work:** Dashboard development in `feature/dashboard`

## License

MIT License - See [docs/LICENSE](docs/LICENSE) for details.

## Disclaimer

⚠️ Users are responsible for AWS costs, security, and compliance. See [docs/DISCLAIMER.md](docs/DISCLAIMER.md) for full terms.
