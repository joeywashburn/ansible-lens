# Platform Setup Guide

This guide walks you through configuring your automation platform (OLAM or AWX) to send webhook notifications to Ansible Lens.

## Step 1: Deploy Ansible Lens

Make sure Ansible Lens is running and accessible from your automation platform:

```bash
# Via Docker Compose
docker-compose up -d

# Via Kubernetes/Helm
helm install ansible-lens ./helm/ansible-lens \
  --values ./helm/ansible-lens/values-olam.yaml \
  --namespace ansible-lens \
  --create-namespace
```

The webhook endpoint will be available at: `http://your-server:8000/webhook`

## Step 2: Create Webhook Notification

### Via Web UI

1. **Navigate to Notifications**
   - Log into your automation platform (OLAM or AWX)
   - Click on **Notifications** in the left sidebar
   - Click the **Add** button

2. **Configure Notification**
   - **Name**: `Ansible Lens Reporter`
   - **Organization**: Select your organization
   - **Type**: Select **Webhook** from the dropdown

3. **Webhook Configuration**
   - **Target URL**: `http://your-server:8000/webhook`
   - **HTTP Method**: `POST`
   - **HTTP Headers**: Leave empty (or add custom headers if needed)
   - **Disable SSL Verification**: Check this box (for internal use)
   - **Username**: Leave empty
   - **Password**: Leave empty

4. **Message Customization** (Optional)

   The platform sends a default payload that includes:
   - `id` - Job ID
   - `name` - Job name
   - `status` - Job status
   - `created`, `started`, `finished` - Timestamps
   - `elapsed` - Duration in seconds
   - `playbook`, `inventory`, `limit` - Job details
   - `host_status_counts` - Success/failure counts

   Leave the message templates as default unless you have specific needs.

5. **Save and Test**
   - Click **Save**
   - Click the **Test** button to verify connectivity
   - You should see a success message

## Step 3: Enable Notifications on Job Templates

### For a Specific Job Template

1. Navigate to **Templates** in the left sidebar
2. Click on the job template you want to enable reporting for
3. Scroll down to the **Notifications** section
4. Click **Enable** for the following events:
   - ✓ **Start** (optional - if you want to track when jobs begin)
   - ✓ **Success** (recommended)
   - ✓ **Failure** (recommended)
5. Select **Ansible Lens Reporter** from the list
6. Click **Save**

### For All Job Templates (via Organization)

1. Navigate to **Organizations**
2. Select your organization
3. Click on **Notifications**
4. Enable **Ansible Lens Reporter** for default notifications
5. New job templates will inherit these settings

## Step 4: Test the Integration

### Run a Test Job

1. Navigate to a job template with notifications enabled
2. Click **Launch**
3. Wait for the job to complete
4. Open Ansible Lens at `http://your-server:8000`
5. You should see the job report appear on the dashboard!

### Send a Test Webhook Manually

You can also test using the provided test script:

```bash
python3 examples/test_webhook.py
```

This will send sample successful and failed job payloads.

## Step 5: Verify in Ansible Lens

Visit your Ansible Lens dashboard:

```
http://your-server:8000
```

You should see:
- Job cards with status badges
- Success/failure statistics
- Searchable job history
- Click any job for detailed report

## Troubleshooting

### Test Button Fails

**Problem**: "Connection refused" or "Could not reach webhook"

**Solutions**:
1. Verify Ansible Lens is running: `docker-compose ps` or `kubectl get pods`
2. Check firewall rules allow port 8000
3. Use server's IP address, not `localhost` or `127.0.0.1`
4. If automation platform is in Docker, ensure network connectivity between containers
5. Check platform can reach the URL: `curl http://your-server:8000/health`

### Jobs Run But No Reports Appear

**Problem**: Jobs complete but nothing shows in Ansible Lens

**Solutions**:
1. Verify notifications are enabled on the job template
2. Check notification history in your automation platform: **Notifications** → **Ansible Lens Reporter** → **Activity Stream**
3. Review Ansible Lens logs:
   - Docker: `docker-compose logs -f app`
   - Kubernetes: `kubectl logs -f deployment/ansible-lens -n ansible-lens`
4. Ensure the job template has the notification associated
5. Check platform system settings allow outbound HTTP requests

### Reports Show But Missing Data

**Problem**: Reports appear but have incomplete information

**Solutions**:
1. Check automation platform webhook payload format (may vary by version)
2. Review raw payload in Ansible Lens report (expand "Raw Payload" section)
3. Update `app/report_processor.py` if needed for your platform version
4. Check automation platform logs for webhook sending errors

### SSL Certificate Errors

**Problem**: Platform refuses to send webhook due to SSL verification

**Solutions**:
1. Check "Disable SSL Verification" in notification settings
2. For production, set up proper SSL certificate for Ansible Lens
3. Use a reverse proxy (nginx) with valid SSL cert in front of Ansible Lens

## Advanced Configuration

### Custom Headers

If you need to secure the webhook endpoint, you can add custom headers:

1. In notification settings, add **HTTP Headers**:
   ```json
   {
     "X-API-Key": "your-secret-key-here"
   }
   ```

2. Modify `app/main.py` to validate the header:
   ```python
   from fastapi import Header, HTTPException

   @app.post("/webhook")
   async def receive_webhook(
       payload: dict,
       x_api_key: str = Header(None),
       db: Session = Depends(get_db)
   ):
       if x_api_key != "your-secret-key-here":
           raise HTTPException(status_code=401, detail="Invalid API key")
       # ... rest of code
   ```

### Multiple Automation Platform Instances

If you have multiple instances (OLAM + AWX), they can all send to the same Ansible Lens instance. Each job will be identified by its unique `job_id`.

### Filtering Which Jobs to Report

To only report certain jobs:

1. Create separate notification types for different teams/projects
2. Only enable notifications on specific job templates
3. Use organizations to control notification defaults

## Webhook Payload Reference

Automation platforms send payloads similar to this:

```json
{
  "id": 123,
  "name": "Deploy Application",
  "url": "https://automation.example.com/#/jobs/playbook/123",
  "created_by": "admin",
  "status": "successful",
  "started": "2025-01-15T10:30:05.123456Z",
  "finished": "2025-01-15T10:35:30.654321Z",
  "elapsed": 325.5,
  "job_explanation": "",
  "playbook": "deploy.yml",
  "inventory": "Production",
  "limit": "webservers",
  "extra_vars": "{}",
  "host_status_counts": {
    "ok": 5,
    "changed": 3,
    "dark": 0,
    "failures": 0,
    "ignored": 0,
    "processed": 5,
    "rescued": 0,
    "skipped": 2
  }
}
```

Fields may vary depending on your platform version.

## Platform-Specific Notes

### OLAM (Oracle Linux Automation Manager)

- Based on AWX, so webhook format is nearly identical
- Refer to [Oracle OLAM Documentation](https://docs.oracle.com/en/operating-systems/oracle-linux/automation-manager/)

### AWX

- Open source upstream of Ansible Automation Platform
- Refer to [AWX Notifications Documentation](https://docs.ansible.com/automation-controller/latest/html/userguide/notifications.html)

## Next Steps

Once notifications are working:

1. Share the dashboard URL with your team
2. Bookmark important report URLs
3. Consider adding authentication (SSO/SAML) for production use
4. Set up a reverse proxy with SSL for external access
5. Monitor the PostgreSQL database size and implement archiving if needed

---

For more help, see the main [README.md](README.md) or check the Ansible Lens logs.
