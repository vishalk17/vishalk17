<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563eb,100:6d4aff&height=200&section=header&text=Vishal%20Kapadi&fontSize=56&fontColor=ffffff&fontAlignY=36&desc=Senior%20DevOps%20%2F%20Platform%20Engineer&descSize=20&descAlignY=58" width="100%" alt="Vishal Kapadi, Senior DevOps / Platform Engineer"/>

<p align="center">
  <img src="https://readme-typing-svg.demolab.com?font=Inter&weight=600&size=20&duration=3000&pause=900&color=8AB4FF&center=true&vCenter=true&width=640&lines=Leading+an+on-prem+%E2%86%92+Amazon+EKS+migration;Kubernetes+%C2%B7+AWS+%C2%B7+Real-time+VoIP;Helm+%C2%B7+OpenTofu+%C2%B7+GitOps+%C2%B7+Observability;Incidents+owned+from+diagnosis+to+RCA" alt="Typing intro"/>
</p>

<p align="center">
  <a href="https://vishalk17.github.io/"><img src="https://img.shields.io/badge/Portfolio-vishalk17.github.io-2563eb?style=for-the-badge&logo=githubpages&logoColor=white" alt="Portfolio"/></a>
  <a href="https://vishalk17.github.io/resume.html"><img src="https://img.shields.io/badge/Resume-View-6d4aff?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume"/></a>
  <a href="https://www.linkedin.com/in/vishal-kapadi"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"/></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/3.5%2B_yrs-production_platform-0b0f17?style=flat-square&labelColor=2563eb" alt="3.5+ years"/>
  <img src="https://img.shields.io/badge/~38-Helm_charts-0b0f17?style=flat-square&labelColor=2563eb" alt="~38 Helm charts"/>
  <img src="https://img.shields.io/badge/22-OpenTofu_modules-0b0f17?style=flat-square&labelColor=6d4aff" alt="22 OpenTofu modules"/>
  <img src="https://img.shields.io/badge/1%2C238_%E2%86%92_0-HIGH%2FCRITICAL_CVEs-0b0f17?style=flat-square&labelColor=6d4aff" alt="1,238 to 0 HIGH/CRITICAL CVEs"/>
</p>

---

### 👋 About me

I run the infrastructure of a production **UCaaS / VoIP platform** on Kubernetes, and I'm leading its migration from on-prem Kubernetes to **private Amazon EKS**. Based in Nashik, India.

- ☁️ **AWS foundation as code:** OpenTofu modules for VPC, EKS, RDS, VPN, IAM and Network Firewall, plus hybrid site-to-site VPN with BGP.
- ⎈ **Kubernetes platform:** a Helm chart library running Kamailio, FreeSWITCH, RTPEngine, Kafka (Strimzi) and MongoDB on both on-prem and EKS.
- 🔐 **Security:** hardened non-root images, External Secrets with IRSA, SSO at Envoy Gateway, and breach investigations reproduced end to end.
- 📈 **Observability:** Prometheus, Grafana, Loki and Alloy, with custom alerts to email, Teams and Google Chat.
- 🚀 **CI/CD:** GitHub Actions with Trivy scans, and GitOps with ArgoCD.

### 🧰 Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=aws,kubernetes,docker,terraform,ansible,githubactions,git,linux&theme=dark" alt="AWS, Kubernetes, Docker, Terraform, Ansible, GitHub Actions, Git, Linux"/>
  <br/>
  <img src="https://skillicons.dev/icons?i=prometheus,grafana,kafka,mongodb,mysql,nginx,go,bash,python&theme=dark" alt="Prometheus, Grafana, Kafka, MongoDB, MySQL, Nginx, Go, Bash, Python"/>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Helm-0F1689?style=flat-square&logo=helm&logoColor=white" alt="Helm"/>
  <img src="https://img.shields.io/badge/OpenTofu-FFDA18?style=flat-square&logo=opentofu&logoColor=black" alt="OpenTofu"/>
  <img src="https://img.shields.io/badge/ArgoCD-EF7B4D?style=flat-square&logo=argo&logoColor=white" alt="ArgoCD"/>
  <img src="https://img.shields.io/badge/Envoy_Gateway-AC6199?style=flat-square&logo=envoyproxy&logoColor=white" alt="Envoy Gateway"/>
  <img src="https://img.shields.io/badge/Trivy-1904DA?style=flat-square&logo=aqua&logoColor=white" alt="Trivy"/>
  <img src="https://img.shields.io/badge/Loki-F46800?style=flat-square&logo=grafana&logoColor=white" alt="Loki"/>
  <img src="https://img.shields.io/badge/Kamailio-2563eb?style=flat-square" alt="Kamailio"/>
  <img src="https://img.shields.io/badge/FreeSWITCH-2563eb?style=flat-square" alt="FreeSWITCH"/>
  <img src="https://img.shields.io/badge/RTPEngine-2563eb?style=flat-square" alt="RTPEngine"/>
</p>

### 📌 Selected projects

| | Project | What it is |
| :---: | --- | --- |
| 📞 | **[k8s-voip-stack](https://github.com/vishalk17/k8s-voip-stack-kamailio-freeswitch-rtpengine)** | Kamailio, FreeSWITCH and RTPEngine on Kubernetes: the baseline for running a production SIP and media stack on K8s |
| 🛡️ | **[envoy-api-gateway-oidc](https://github.com/vishalk17/envoy-Api-gateway-exAuth-OIDC-securityPolicy)** | Gateway API with external auth and an OIDC SecurityPolicy on Envoy Gateway |
| 🔑 | **[mcp-casdoor](https://github.com/vishalk17/mcp-casdoor)** | MCP server in Go with OIDC authentication through Casdoor |
| 📈 | **[observability-stack-kubernetes](https://github.com/vishalk17/observability-stack-kubernetes)** | Metrics and logging stack for Kubernetes |
| 🕵️ | **[exploits-analysis](https://github.com/vishalk17/exploits-analysis)** | A real breach, file upload to root via PwnKit (CVE-2021-4034): traced, reproduced and fixed |

### 🌍 Open source

- **[Casdoor](https://github.com/casdoor/casdoor)** (IAM / SSO, 15k⭐): fixed the official Helm chart's HPA memory metric, which blocked installs with autoscaling enabled. Merged upstream.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:6d4aff,100:2563eb&height=110&section=footer" width="100%" alt=""/>
