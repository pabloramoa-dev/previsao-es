"""Regressões específicas do destino e filtros do Espírito Santo."""
import datetime as dt
from pathlib import Path
import yaml
from plantao_es import coletar, renderizar, simulacao


def test_cadastro_es_e_filtro_inmet(monkeypatch):
    places = coletar.locais()
    assert len(places) == 78
    assert all(str(p['ibge']).startswith('32') for p in places)
    requested = []
    class Response:
        def json(self):
            return {'hoje':[{'id':1,'municipios':'Aracaju - SE (2800308)'},
                            {'id':2,'municipios':'Vitória - ES (3205309)'}], 'futuro':[]}
        content=b'<alert xmlns="urn:oasis:names:tc:emergency:cap:1.2"><status>Test</status></alert>'
    def get(url,params=None):
        requested.append(url)
        return Response()
    monkeypatch.setattr(coletar,'obter',get)
    coletar.avisos_inmet(dt.datetime.now(dt.timezone.utc))
    assert any(u.endswith('/2') for u in requested)
    assert not any(u.endswith('/1') for u in requested)


def test_legenda_alerta_es_sem_hashtags(tmp_path,monkeypatch):
    monkeypatch.setattr(renderizar,'OUT',tmp_path)
    script=renderizar.roteiro(simulacao.consulta_simulada())
    assert '@previsaonoes' in script['legenda']
    assert '#' not in script['legenda']
    assert script['simulacao'] is True


def test_identidade_e_historia_isoladas():
    config=yaml.safe_load(Path('config/estado.yaml').read_text())
    assert config['handle']=='previsaonoes'
    assert config['uf']=='ES'
    assert not any(config['hashtags'].values())
    assert config['duracao_max_s']==120
