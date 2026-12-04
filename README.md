# Containerized Infrastructure Monitoring Platform

## Overview

This project demonstrates the design and deployment of a containerized infrastructure monitoring platform using Docker, Prometheus, Grafana, Node Exporter, and a custom Python uptime-monitoring service.

The platform monitors website availability, tracks response times, detects service failures, generates health logs, and visualizes infrastructure metrics through Grafana dashboards.

This project was built to develop hands-on experience with Site Reliability Engineering (SRE), infrastructure monitoring, observability, containerization, and DevOps practices.

---

## Architecture

```text
Docker Compose
├── Grafana
├── Prometheus
├── Node Exporter
└── Python Uptime Monitor
```

### Components

**Grafana**
- Dashboard visualization
- Infrastructure monitoring
- Metrics analysis

**Prometheus**
- Metric collection
- Time-series monitoring
- Data storage

**Node Exporter**
- CPU monitoring
- Memory monitoring
- Disk monitoring
- Network monitoring

**Python Uptime Monitor**
- Website availability checks
- Response-time tracking
- Failure detection
- Health logging

---

## Technologies Used

- Docker
- Docker Compose
- Python
- Grafana
- Prometheus
- Node Exporter
- Linux
- Requests Library

---

## Features

### Infrastructure Monitoring

- CPU utilization monitoring
- Memory monitoring
- Disk usage tracking
- Network monitoring
- System uptime visibility

### Service Monitoring

- Website availability monitoring
- Automated health checks
- Response-time measurement
- Failure detection
- Multi-site monitoring

### Reliability Engineering

- Error handling
- Health logging
- Service status tracking
- Infrastructure observability
- Repeatable containerized deployments

---

## Sample Monitoring Output

```text
Checked at: 2026-12-04 17:01:27

https://www.google.com is UP!
Response Time: 0.384 seconds

https://github.com is UP!
Response Time: 0.408 seconds

https://linkedin.com/in/hannah-carrasco is UP!
Response Time: 0.261 seconds

https://this-web-site-does-not-exist-12345.com is DOWN!

Successful Checks: 3
Failed Checks: 1
```

---

## Setup

Build the image:

```bash
docker build -t uptime-monitor .
```

Start the monitoring platform:

```bash
docker compose up -d
```

View running containers:

```bash
docker ps
```

Open Grafana:

```text
http://localhost:3000
```

Open Prometheus:

```text
http://localhost:9090
```

---


## Screenshots

### Grafana Dashboard

![Grafana Dashboard](./screenshots/grafana-dashboard.png)

### Running Containers

![Running Containers](./screenshots/docker-containers.png)

### Docker Desktop

![Docker Desktop](./screenshots/docker-desktop.png)


---

## Skills Demonstrated

- Site Reliability Engineering (SRE)
- Infrastructure Monitoring
- Observability
- Docker Containerization
- Docker Compose
- Python Automation
- Troubleshooting
- Root Cause Analysis
- Service Reliability
- Linux Administration
- Performance Monitoring
- Technical Documentation

---

## Future Improvements

- Grafana Alerting
- Prometheus Alert Manager
- Email Notifications
- Kubernetes Deployment
- Cloud Deployment on AWS
- Container Health Checks
- Service-Level Objective (SLO) Monitoring