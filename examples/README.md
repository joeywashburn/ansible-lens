# Examples and Test Utilities

This directory contains examples and utilities for testing Ansible Lens.

## Test Webhook Script

`test_webhook.py` - Send sample webhook payloads to test your Ansible Lens deployment.

### Prerequisites

The test script requires the `requests` library:

```bash
# Install dev dependencies (includes requests)
pip install -r requirements-dev.txt

# Or just install requests
pip install requests
```

### Usage

```bash
# Make sure Ansible Lens is running
# Then run the test script:
python3 examples/test_webhook.py

# Or specify a different URL:
python3 examples/test_webhook.py http://your-server:8000
```

This will send three sample job reports:
1. Successful deployment job
2. Failed database update job
3. Successful system updates job

### What it does

- Tests the `/webhook` endpoint
- Validates the service is accepting webhooks
- Creates sample reports you can view in the dashboard
- Useful for development, testing, and demonstrations

## Sample Webhook Payloads

The `payloads/` directory contains example webhook JSON files that match what your automation platform sends.

### Files

- `successful_job.json` - Example successful job
- `failed_job.json` - Example failed job
- `mixed_results.json` - Example job with some failures

### Manual Testing

You can manually send these payloads with curl:

```bash
curl -X POST http://localhost:8000/webhook \
  -H "Content-Type: application/json" \
  -d @examples/payloads/successful_job.json
```

## Using in Development

These examples are perfect for:

- Testing your local development environment
- Verifying Docker/Kubernetes deployments
- Demonstrating Ansible Lens to others
- CI/CD pipeline testing
- Understanding the webhook payload format

## Contributing

If you have real-world webhook examples from different platform versions, please contribute them!
