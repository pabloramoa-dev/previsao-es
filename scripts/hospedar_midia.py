"""Entrega MP4/capa à Meta: Cloudinary configurado, ou Release de repo público."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
from urllib.parse import urlparse, unquote
import requests


def hospedar():
    video = Path('output/REEL.mp4')
    capa = Path('output/CAPA.jpg')
    if not video.is_file():
        raise SystemExit('MP4 ausente')
    config = os.environ.get('CLOUDINARY_URL', '')
    urls = {}
    files = [('url', video, 'video')]
    if capa.is_file():
        files.append(('capa', capa, 'image'))
    if config:
        parsed = urlparse(config)
        if parsed.scheme != 'cloudinary' or not all([parsed.username, parsed.password, parsed.hostname]):
            raise SystemExit('CLOUDINARY_URL inválida')
        for key, path, resource in files:
            timestamp = str(int(time.time()))
            signature = hashlib.sha1(('timestamp='+timestamp+unquote(parsed.password)).encode()).hexdigest()
            with path.open('rb') as stream:
                response = requests.post(
                    f'https://api.cloudinary.com/v1_1/{parsed.hostname}/{resource}/upload',
                    data={'api_key': unquote(parsed.username), 'timestamp': timestamp, 'signature': signature},
                    files={'file': (path.name, stream)}, timeout=(15, 300))
            if response.status_code != 200:
                raise SystemExit(f'Falha no upload de mídia: HTTP {response.status_code}')
            url = response.json().get('secure_url', '')
            if not url.startswith('https://'):
                raise SystemExit('Hospedagem não retornou URL HTTPS')
            urls[key] = url
    else:
        repo = os.environ['GITHUB_REPOSITORY']
        visibility = subprocess.check_output(['gh','repo','view',repo,'--json','visibility','-q','.visibility'],text=True).strip()
        if visibility != 'PUBLIC':
            raise SystemExit('Configure CLOUDINARY_URL: Release privado não pode ser baixado pela Meta.')
        tag = 'midia-'+os.environ['GITHUB_RUN_ID']+'-'+os.environ.get('GITHUB_RUN_ATTEMPT','1')
        subprocess.run(['gh','release','create',tag,*[str(p) for _,p,_ in files],'--title',tag,'--notes','Mídia do canal'],check=True)
        urls = {key:f'https://github.com/{repo}/releases/download/{tag}/{path.name}' for key,path,_ in files}
    with open(os.environ['GITHUB_OUTPUT'],'a') as output:
        for key,url in urls.items():
            output.write(f'{key}={url}\n')
    print('Mídia hospedada para publicação')


if __name__ == '__main__':
    hospedar()
