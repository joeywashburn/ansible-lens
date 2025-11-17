# Ansible Lens Helm Chart

Deploy Ansible Lens to Kubernetes with Helm for beautiful, user-friendly automation reports.

## Prerequisites

- Kubernetes 1.19+
- Helm 3.0+
- PostgreSQL (included by default, or bring your own)

## Installation

### Quick Start (OLAM)

```bash
helm install ansible-lens ./ansible-lens \
  --values ./ansible-lens/values-olam.yaml \
  --namespace ansible-lens \
  --create-namespace
```

### For AWX

```bash
helm install ansible-lens ./ansible-lens \
  --values ./ansible-lens/values-awx.yaml \
  --namespace ansible-lens \
  --create-namespace
```

## Configuration

### Platform Selection

Choose your automation platform by using the appropriate values file:

- **OLAM**: `values-olam.yaml` (Oracle Linux Automation Manager)
- **AWX**: `values-awx.yaml`

Or customize in your own values file:

```yaml
platform:
  name: "Your Platform Name"
  shortName: "SHORT"
  docsUrl: "https://docs.example.com/"
```

### Database Options

#### Use Built-in PostgreSQL (Default)

```yaml
postgresql:
  enabled: true
  auth:
    username: ansible_lens
    password: change-me-in-production
    database: ansible_lens
  primary:
    persistence:
      enabled: true
      size: 10Gi
```

#### Use External PostgreSQL

```yaml
postgresql:
  enabled: false

externalDatabase:
  host: "your-postgres-host"
  port: 5432
  database: ansible_lens
  username: ansible_lens
  password: your-password
```

### Ingress Configuration

Enable ingress to expose Ansible Lens externally:

```yaml
ingress:
  enabled: true
  className: "nginx"
  hosts:
    - host: ansible-lens.example.com
      paths:
        - path: /
          pathType: Prefix
  tls:
    - secretName: ansible-lens-tls
      hosts:
        - ansible-lens.example.com
```

### Resource Limits

Adjust based on your expected load:

```yaml
resources:
  limits:
    cpu: 1000m
    memory: 1Gi
  requests:
    cpu: 500m
    memory: 512Mi
```

### Auto-scaling

Enable horizontal pod autoscaling:

```yaml
autoscaling:
  enabled: true
  minReplicas: 2
  maxReplicas: 10
  targetCPUUtilizationPercentage: 80
```

## Accessing the Application

### Port Forward (Development)

```bash
kubectl port-forward -n ansible-lens svc/ansible-lens 8080:80
```

Then access at: http://localhost:8080

### Via Ingress (Production)

If ingress is enabled, access at your configured hostname.

## Webhook Configuration

Once deployed, configure your automation platform to send webhooks:

### Get the webhook URL:

```bash
# If using ingress
echo "https://ansible-lens.example.com/webhook"

# If using port-forward
echo "http://your-cluster-ip/webhook"

# If using LoadBalancer
kubectl get svc -n ansible-lens ansible-lens
```

### In OLAM/AWX:

1. Go to **Notifications**
2. Create new **Webhook** notification
3. Set URL to: `http://your-url/webhook`
4. Enable on Success and Failure events
5. Associate with job templates

## Upgrading

```bash
helm upgrade ansible-lens ./ansible-lens \
  --namespace ansible-lens \
  --values your-values.yaml
```

## Uninstalling

```bash
helm uninstall ansible-lens --namespace ansible-lens
```

To also delete the namespace:

```bash
kubectl delete namespace ansible-lens
```

## Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `platform.name` | Full platform name | `OLAM` |
| `platform.shortName` | Short platform name | `OLAM` |
| `platform.docsUrl` | Platform documentation URL | Oracle OLAM docs |
| `app.name` | Application name | `Ansible Lens` |
| `app.port` | Application port | `8000` |
| `postgresql.enabled` | Enable bundled PostgreSQL | `true` |
| `postgresql.auth.username` | PostgreSQL username | `ansible_lens` |
| `postgresql.auth.password` | PostgreSQL password | `ansible_lens_password` |
| `ingress.enabled` | Enable ingress | `false` |
| `resources.limits.cpu` | CPU limit | `500m` |
| `resources.limits.memory` | Memory limit | `512Mi` |

## Troubleshooting

### Check pod status

```bash
kubectl get pods -n ansible-lens
kubectl logs -n ansible-lens deployment/ansible-lens
```

### Database connection issues

```bash
kubectl exec -it -n ansible-lens deployment/ansible-lens -- env | grep DATABASE
```

### Test webhook

```bash
curl -X POST http://your-url/webhook \
  -H "Content-Type: application/json" \
  -d '{"id": 1, "name": "test", "status": "successful"}'
```

## Support

For issues, questions, or contributions, visit:
https://github.com/joeywashburn/ansible-lens
