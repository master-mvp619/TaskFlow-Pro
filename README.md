# TaskFlow Pro (Flask)

App de **tareas** con login, sesiones, SQLite, CSRF, validación frontend y backend, y headers de seguridad. Preparada para análisis **SAST (SonarQube)**, **DAST (OWASP ZAP)** y **escaneo de contenedores (Trivy)**.

## Credenciales demo
- Usuario: `demo@taskflow.local`
- Contraseña: `Demo!2025`

## Requisitos
- Python 3.11+ (opcional para ejecución sin Docker)
- Docker (recomendado)
- SonarQube + SonarScanner (SAST)
- OWASP ZAP (DAST)
- Trivy

## Ejecución local (Python)
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py  # crea DB y usuario demo
FLASK_APP=wsgi.py flask run -h 0.0.0.0 -p 5000
```

## Docker
```bash
docker build -t mvp619/taskflow-pro:1.0.0 .
docker run -d --name taskflow-pro   -p 5000:5000   -v taskflow_data:/app/instance   -e SECRET_KEY="cambia_esto"   mvp619/taskflow-pro:1.0.0
```

## SAST (SonarQube)
1. `docker run -d --name sonarqube -p 9000:9000 sonarqube:community`
2. Crea un **token** en `http://localhost:9000`
3. Ejecuta `sonar-scanner` desde este repo (ver `sonar-project.properties`).

## DAST (ZAP)
```bash
mkdir -p reports
docker run --rm -v $(pwd)/reports:/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable   zap-baseline.py -t http://172.17.0.1:5000 -r zap-baseline.html
docker run --rm -v $(pwd)/reports:/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable   zap-full-scan.py -t http://172.17.0.1:5000 -r zap-full.html
```

## Trivy
```bash
trivy image --severity HIGH,CRITICAL mvp619/taskflow-pro:1.0.0 --format table --output trivy-image.txt
trivy fs --scanners vuln,secret,misconfig . --format table --output trivy-fs.txt
```

## Licencia
MIT
