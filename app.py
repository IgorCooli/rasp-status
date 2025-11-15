from flask import Flask, render_template
import psutil
import os
import datetime
from typing import List, Dict, Any

try:
    import docker  # type: ignore
    _docker_available = True
except Exception:
    docker = None  # type: ignore
    _docker_available = False

app = Flask(__name__)

# Função para pegar temperatura da CPU (funciona em muitos Raspberry Pi)
def get_cpu_temp():
    try:
        with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
            temp = int(f.read()) / 1000.0
        return temp
    except Exception:
        return None

@app.route('/status')
def status():
    cpu_percent = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    temp = get_cpu_temp()
    containers: List[Dict[str, Any]] = []
    docker_error: str | None = None

    if _docker_available:
        try:
            client = docker.from_env()
            docker_containers = client.containers.list(all=True)
            for c in docker_containers:
                try:
                    container_name = c.name
                    image_name = c.image.tags[0] if c.image.tags else c.image.short_id
                    status_text = c.status
                    created_at = None
                    if hasattr(c, 'attrs') and c.attrs and 'Created' in c.attrs:
                        try:
                            created_at = datetime.datetime.fromisoformat(c.attrs['Created'].replace('Z', '+00:00'))
                        except Exception:
                            created_at = None
                    ports_repr = c.attrs.get('NetworkSettings', {}).get('Ports', {}) if hasattr(c, 'attrs') else {}
                    containers.append({
                        'name': container_name,
                        'image': image_name,
                        'status': status_text,
                        'created': created_at,
                        'ports': ports_repr,
                        'id': c.short_id,
                    })
                except Exception:
                    continue
        except Exception as e:
            docker_error = str(e)
    else:
        docker_error = 'Docker SDK não disponível'
    return render_template('status.html',
                           cpu_percent=cpu_percent,
                           mem=mem,
                           disk=disk,
                           temp=temp,
                           containers=containers,
                           docker_error=docker_error)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True) 