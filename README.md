# Previsão no ES — @previsaonoes

Pipeline do Espírito Santo baseado no motor de Sergipe (origem: commit 7a28d0ad3bf0bb9b4607caad6b2cd70b2ef58b3e), com Bira de manhã, Bia à noite e quadro regional HyperFrames.

78 municípios, 8 regiões imediatas e 4 intermediárias do IBGE. Seis grupos editoriais: Grande Vitória, Região Serrana, Litoral Norte, Noroeste, Sul Capixaba e Caparaó. As cidades alternam por rodízio persistente. Coordenadas das sedes: kelvins/municipios-brasileiros (MIT); malha e divisão territorial: IBGE. Dados territoriais obtidos em 17/12/2026.

| Horário de Brasília | Edição preparada |
|---|---|
| 6h | Bira — previsão do dia |
| 10h | Consulta de avisos oficiais INMET/Defesa Civil via IDAP; publica somente com aviso elegível |
| 18h | Bia — atualização e amanhã |

Legendas com palavras-chave naturais, cidades e fontes, sem hashtags. Limite configurado de 120 segundos. Reels, capas e replicação em Stories conforme os workflows. Filtro de alertas restrito aos municípios ES (código IBGE 32); até dez cidades por nome, acima disso quantidade. Históricos e filas começam vazios.

## Situação e conexão

Código preparado; publicação permanece inativa até conexão e validação. Nenhuma credencial de Sergipe foi copiada. Os horários do GitHub Actions estão preparados, mas dependem de `AUTOMATION_ENABLED=true`; o agendador pode atrasar. Um disparador externo pontual não foi instalado.

Em Settings → Secrets and variables → Actions:

| Tipo | Nome | Valor |
|---|---|---|
| Secret | IG_USER_ID | ID da conta profissional @previsaonoes |
| Secret | IG_ACCESS_TOKEN | Token autorizado para essa conta e publicação |
| Secret | CLOUDINARY_URL | Credencial da hospedagem Cloudinary existente, no formato cloudinary://API_KEY:API_SECRET@CLOUD_NAME |
| Variable | EXPECTED_IG_USERNAME | previsaonoes |
| Variable | AUTOMATION_ENABLED | false durante os testes; true após validação |
| Variable | IG_CONNECTED_AT | Data real de conexão verificada, ISO 8601 com fuso |

O repositório privado requer hospedagem acessível à Meta. `scripts.hospedar_midia` usa CLOUDINARY_URL nos Reels, alertas e comunicados; sem ela, recusa Releases privados. Não cria conta nem contrata plano de hospedagem. Mídias externas exigem política de retenção no serviço; a limpeza de Releases não remove esses uploads.

1. Cadastrar as credenciais por interface segura; não colocar tokens em arquivos, commits ou mensagens.
2. Executar **Token Health**, conferir status `verified`, destino e identidade.
3. Executar **Piloto Espírito Santo — previsão atualizada (sem publicar)** e conferir MP4, voz, legenda e capa.
4. Executar plantão com simulação e confirmar filtro ES. Simulações não podem publicar.
5. Confirmar hospedagem acessível, registrar IG_CONNECTED_AT e ativar AUTOMATION_ENABLED.

A base mantém uma pausa interna de 96 horas após a conexão, não uma exigência da Meta. A variável IG_LIBERACAO_ANTECIPADA=autorizada permite antecipação somente quando o titular a solicitar. O atendimento aos comentários é uma integração separada e não foi conectado.

## Validação local

```bash
pip install -r requirements/test.txt shapely pillow
python scripts/isolation_guard.py
python -m scripts.validar_estado
python -m scripts.es.validar_territorio
python -m scripts.sincronizar_marca --check
python -m pytest -q
```
