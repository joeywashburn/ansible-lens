# Quick Start Guide - Ansible Lens

Get up and running in 5 minutes!

## Prerequisites

- Docker and Docker Compose installed
- That's it!

## Installation

### 1. Start the service

```bash
docker-compose up -d
```

This will:
- Download PostgreSQL and Python images
- Build the application
- Start both containers
- Create the database automatically

### 2. Verify it's running

```bash
docker-compose ps
```

You should see both `ansible_lens_app` and `ansible_lens_db` running.

Visit: http://localhost:8000

You should see the dashboard (empty at first).

### 3. Send a test webhook

```bash
python3 test_webhook.py
```

This will send 3 sample job reports to the service.

Refresh the dashboard - you should see the test jobs!

### 4. Configure AWX

See [AWX_SETUP.md](AWX_SETUP.md) for detailed instructions.

**Quick version:**

1. In AWX, go to **Notifications** → **Add**
2. Type: **Webhook**
3. URL: `http://your-server-ip:8000/webhook`
4. Disable SSL verification
5. Save and test
6. Enable on your job templates

## Useful Commands

```bash
# View logs
docker-compose logs -f app

# Stop the service
docker-compose down

# Restart the service
docker-compose restart

# Remove everything (including data!)
docker-compose down -v

# Using Makefile (easier)
make up      # Start
make logs    # View logs
make down    # Stop
make test    # Send test webhooks
make clean   # Remove everything
```

## Accessing the Service

- **Dashboard**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs (FastAPI auto-generated)
- **Health Check**: http://localhost:8000/health

## What's Next?

1. Configure AWX to send real webhooks (see [AWX_SETUP.md](AWX_SETUP.md))
2. Share the dashboard URL with your team
3. Customize the port or database settings in `docker-compose.yml`
4. Add SSL/authentication for production use

## Troubleshooting

### Port 8000 already in use

Edit `docker-compose.yml` and change the port:

```yaml
app:
  ports:
    - "9000:8000"  # Use port 9000 instead
```

### Database won't start

```bash
docker-compose down -v
docker-compose up -d
```

### Can't connect from AWX

- Use your server's IP address, not `localhost`
- Check firewall allows port 8000
- Verify with: `curl http://your-server-ip:8000/health`

## Project Structure

```
ansible_lens/
├── app/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Database models
│   ├── report_processor.py  # AWX data transformation
│   └── templates/           # HTML templates
├── docker-compose.yml       # Docker orchestration
├── Dockerfile              # Application container
├── requirements.txt        # Python dependencies
└── test_webhook.py         # Test script
```

## Learn More

- [README.md](README.md) - Full documentation
- [AWX_SETUP.md](AWX_SETUP.md) - AWX configuration guide
- FastAPI Docs: http://localhost:8000/docs

---

Need help? Check the logs: `docker-compose logs -f app`
