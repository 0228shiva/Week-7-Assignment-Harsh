# TechFlow Automation Sustainment

## Setup Instructions
```bash
pip install -r requirements.txt
python automation_monitor.py
```
Optional: Integrate with Prometheus server for metrics scraping.

## Repository Structure
- sustainment_model.md
- governance_model.md
- compliance_strategy.md
- automation_monitor.py

## Deployment
- Dockerfile included for containerization.
- GitHub Actions workflow for CI/CD deployment.

## Maintenance
- Log rotation implemented via system tools.
- Secret rotation recommended every 90 days.
- Apply security updates monthly.
