# Ansible Lens

> Beautiful, user-friendly reports for your Ansible automation jobs

Transform raw Ansible/AWX/OLAM output into gorgeous, business-friendly HTML reports that everyone can understand.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-green.svg)

## Why Ansible Lens?

Ansible automation output is technical and hard for non-technical users to understand. Ansible Lens solves this by:

- **Visual Status Indicators**: Color-coded success/failure with icons
- **Plain Language**: Business-friendly summaries instead of stdout logs
- **Modern UI**: Beautiful, responsive interface with dark mode
- **Platform Agnostic**: Works with OLAM and AWX
- **Easy Deployment**: Docker Compose OR Kubernetes/Helm
- **No Configuration Required**: Works out of the box

## Features

✅ Webhook integration with OLAM/AWX  
✅ Beautiful table-based dashboard  
✅ Detailed per-job reports  
✅ Success rate visualization  
✅ Search and filter capabilities  
✅ Dark mode support  
✅ Mobile responsive  
✅ RESTful API  
✅ PostgreSQL backend  
✅ Docker & Kubernetes ready  

## Screenshots

*Dashboard showing all automation jobs in a clean table format*

*Detailed job report with visual status indicators*

*Works perfectly in both light and dark modes*

## Quick Start

### Option 1: Docker Compose (Fastest)

```bash
git clone https://github.com/joeywashburn/ansible-lens.git
cd ansible-lens

# Start the application
docker-compose up -d

# View at http://localhost:8000
```

### Option 2: Kubernetes with Helm (Production)

```bash
# For OLAM (Oracle Linux Automation Manager)
helm install ansible-lens ./helm/ansible-lens \
  --values ./helm/ansible-lens/values-olam.yaml \
  --namespace ansible-lens \
  --create-namespace

# For AWX
helm install ansible-lens ./helm/ansible-lens \
  --values ./helm/ansible-lens/values-awx.yaml \
  --namespace ansible-lens \
  --create-namespace

  --namespace ansible-lens \
  --create-namespace
```

See [Helm README](helm/ansible-lens/README.md) for detailed Kubernetes deployment options.

## Platform Configuration

Ansible Lens supports multiple automation platforms. Configure via environment variables:

### OLAM (Oracle Linux Automation Manager)
```env
PLATFORM_NAME=OLAM
PLATFORM_SHORT_NAME=OLAM
PLATFORM_DOCS_URL=https://docs.oracle.com/en/operating-systems/oracle-linux/automation-manager/
```

### AWX
```env
PLATFORM_NAME=AWX
PLATFORM_SHORT_NAME=AWX
PLATFORM_DOCS_URL=https://docs.ansible.com/automation-controller/
```

```

## Webhook Setup

### 1. In OLAM/AWX

1. Go to **Notifications**
2. Click **Add** and select **Webhook**
3. Configure:
   - **Name**: Ansible Lens Reporter
   - **Type**: Webhook
   - **Target URL**: `http://your-server:8000/webhook`
   - **HTTP Method**: POST
   - **Disable SSL Verification**: Yes (for internal use)
4. Click **Test** to verify
5. Enable on **Success** and **Failure** events
6. Associate with your job templates

### 2. Test the Webhook

```bash
python3 examples/test_webhook.py
```

This sends sample job reports to verify everything works.

## Configuration

All configuration is done via environment variables. Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

### Key Settings

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | See `.env.example` |
| `PORT` | Application port | `8000` |
| `PLATFORM_NAME` | Platform name (OLAM/AWX) | `OLAM` |
| `PLATFORM_SHORT_NAME` | Short platform name | `OLAM` |

## Deployment Options

### Docker Compose (Development/Small Teams)

**Pros:**
- Fastest to get started
- Simple configuration
- Good for small teams
- Easy to update

```bash
docker-compose up -d
```

### Kubernetes + Helm (Production/Enterprise)

**Pros:**
- High availability
- Auto-scaling
- Enterprise-grade
- Easy multi-platform support
- Resource management

See [Helm documentation](helm/ansible-lens/README.md)

## API Endpoints

- `GET /` - Dashboard (HTML)
- `GET /report/{job_id}` - Detailed report (HTML)
- `POST /webhook` - Receive webhooks from automation platform
- `GET /api/reports` - List all reports (JSON)
- `GET /api/report/{job_id}` - Get single report (JSON)
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation (Swagger UI)

## Development

### Local Setup

```bash
# Clone repository
git clone https://github.com/joeywashburn/ansible-lens.git
cd ansible-lens

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies (modern way - recommended)
pip install -e ".[dev]"

# OR install with requirements.txt (traditional)
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run application
uvicorn app.main:app --reload --port 8000
```
```

### Project Structure

```
ansible_lens/
├── app/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Database models
│   ├── config.py            # Platform configuration
│   ├── report_processor.py  # Transform automation data
│   ├── schemas.py           # Pydantic schemas
│   └── templates/           # HTML templates
├── helm/                    # Kubernetes Helm charts
│   └── ansible-lens/
│       ├── Chart.yaml
│       ├── values.yaml
│       ├── values-olam.yaml
│       └── values-awx.yaml
├── docker-compose.yml       # Docker orchestration
├── Dockerfile              # Container image
└── requirements.txt        # Python dependencies
```

## Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Quick Contribution Guide

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL
- **Frontend**: Bootstrap 5, Jinja2 templates
- **Deployment**: Docker, Kubernetes/Helm
- **Typography**: Inter font
- **Icons**: Bootstrap Icons

## Roadmap

- [ ] SSO/SAML authentication (AD integration)
- [ ] Email report summaries
- [ ] Slack/Teams notifications
- [ ] Export reports to PDF
- [ ] Real-time job progress tracking
- [ ] Trend analysis dashboards
- [ ] Multi-tenant support
- [ ] Custom branding/themes

## FAQ

**Q: Does this work with both AWX and OLAM?**
A: Yes! It's fully configurable for both platforms.

**Q: What's the easiest way to deploy?**  
A: Docker Compose for quick start, Helm for production.

**Q: Can I use SQLite instead of PostgreSQL?**  
A: For local development, yes. Set `DATABASE_URL=sqlite:///./ansible_lens.db`

**Q: Do I need to modify my Ansible playbooks?**  
A: No! It works with standard automation platform webhooks.

**Q: Is authentication supported?**  
A: Not yet, but SSO/SAML is on the roadmap.

## Support

- **Documentation**: See this README and [Helm README](helm/ansible-lens/README.md)
- **Issues**: [GitHub Issues](https://github.com/joeywashburn/ansible-lens/issues)
- **Discussions**: [GitHub Discussions](https://github.com/joeywashburn/ansible-lens/discussions)

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

Built with:
- [FastAPI](https://fastapi.tiangolo.com/)
- [Bootstrap](https://getbootstrap.com/)
- [PostgreSQL](https://www.postgresql.org/)
- [Inter Font](https://rsms.me/inter/)

---

**Made with ❤️ to make Ansible automation accessible to everyone**

Star ⭐ this repository if you find it helpful!
