# Docker Compose & K8s OOM Auditor Lite (MIT)

100% offline, zero-dependency Python 3 standard-library CLI to catch dangerous container configurations (`:latest` unpinned tags, `privileged: true`, and database ports like `5432` exposed on `0.0.0.0`) before deployment.

## Quick Start

```bash
python3 docker_oom_lite.py samples/docker-compose.yml
```

Real CLI output on the included sample:

```text
[HIGH] Unpinned :latest image tag detected.
[CRITICAL] privileged: true container detected.
[CRITICAL] Database port 5432 appears exposed on 0.0.0.0.
Total Lite findings: 3
```

## Free Lite vs Pro CLI ($24) vs Complete Mega Bundle v2.2 ($129)

| Feature | Free Lite (MIT) | Pro Auditor CLI ($24 Early Bird, Reg $34) | All-Access Mega Bundle v2.2 ($129, 30 Tools) |
|---|---|---|---|
| `:latest`, `privileged: true` & `0.0.0.0` DB port check | Included | Included | Included |
| Full Kubernetes YAML (Deployment / StatefulSet / DaemonSet) + Compose audit | - | Included | Included |
| Missing CPU/RAM limit OOM scoring (`0-100` + `BLOCK_DEPLOY` gate) | - | Included | Included |
| Exact `Decimal` Hetzner vs DigitalOcean vs AWS Fargate monthly cost comparison | - | Included | Included |
| Dark HTML executive dashboard + JSON + CSV cost breakdown | - | Included | Included |
| All 30 offline dev, finance, n8n & SaaS tools (15 unified modules) | - | - | Included |

- **Get Pro CLI ($24 Early Bird)**: [Docker Compose & K8s Resource, OOM & Cloud Cost Offline Auditor CLI v1.0](https://jess-dev-tools.myshoppex.io/product/docker-compose-k8s-resource-oom-cloud-cost-offline-auditor-cli-v1-0-early-bird-24-value-34)
- **Get All 30 Tools ($129, Save 68%)**: [All-Access Complete Mega Bundle v2.2](https://jess-dev-tools.myshoppex.io/product/all-access-complete-mega-bundle-v2-0-every-offline-tool-n8n-workflow-129-value-397-save-68)
- **Browse Full Catalog & Free Web Calculators**: [Jess Dev Tools](https://jessjcccc-cloud.github.io/)

## License

MIT License.

---

## Free Web Calculators, Guides & Full Offline Suite (30 Tools)

| Tier | What You Get | Link |
|---|---|---|
| **Free Lite (MIT)** | Core zero-dependency offline Python CLI in this repo | Included here |
| **Pro Edition** | Full offline automation, HTML/CSV/JSON executive reports & edge-case checks | [Docker Compose & K8s OOM + Cloud Cost Auditor ($24 Early Bird)](https://jess-dev-tools.myshoppex.io/product/docker-compose-k8s-resource-oom-cloud-cost-offline-auditor-cli-v1-0-early-bird-24-value-34) |
| **All-Access Mega Bundle v2.2 ($129, Save 68%)** | All **30 offline Python CLIs, n8n packs & vaults** (15 unified modules, one-time download) | [Get All 30 Tools ($129)](https://jess-dev-tools.myshoppex.io/product/all-access-complete-mega-bundle-v2-0-every-offline-tool-n8n-workflow-129-value-397-save-68) |

- **Free Interactive Calculator (Zero Backend)**: [4 Free Browser-Only Dev & Finance Calculators](https://jessjcccc-cloud.github.io/tools/)
- **In-Depth Offline Guide**: [12 Free Offline Engineering & Finance Guides](https://jessjcccc-cloud.github.io/guides/)
- **Full 30-Tool Catalog & 4 Free Calculators**: [Jess Dev Tools](https://jessjcccc-cloud.github.io/)
