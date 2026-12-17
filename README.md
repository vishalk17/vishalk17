# Hi, I'm Vishal Kapadi

**Senior DevOps / Platform Engineer** · Kubernetes · AWS · Real-time VoIP · Nashik, India

I run the infrastructure of a production UCaaS / VoIP platform on Kubernetes, and I'm leading its migration from on-prem Kubernetes to private Amazon EKS.

[Portfolio](https://vishalk17.github.io/) · [Resume](https://vishalk17.github.io/resume.html) · [LinkedIn](https://www.linkedin.com/in/vishal-kapadi)

---

### What I work on

- **AWS foundation as code:** OpenTofu modules for VPC, EKS, RDS, VPN, IAM and Network Firewall, with hybrid site-to-site VPN and BGP.
- **Kubernetes platform:** a Helm chart library running Kamailio, FreeSWITCH, RTPEngine, Kafka (Strimzi) and MongoDB on both on-prem and EKS.
- **Security:** hardened non-root container images, secrets with External Secrets and IRSA, SSO with Casdoor at Envoy Gateway, and incident response down to the root cause.
- **Observability:** Prometheus, Grafana, Loki and Alloy, with alerts to email, Teams and Google Chat.
- **CI/CD:** GitHub Actions with Trivy scans, and GitOps with ArgoCD.

### Selected projects

| Project | What it is |
| --- | --- |
| [k8s-voip-stack-kamailio-freeswitch-rtpengine](https://github.com/vishalk17/k8s-voip-stack-kamailio-freeswitch-rtpengine) | Kamailio, FreeSWITCH and RTPEngine on Kubernetes |
| [envoy-Api-gateway-exAuth-OIDC-securityPolicy](https://github.com/vishalk17/envoy-Api-gateway-exAuth-OIDC-securityPolicy) | Gateway API with external auth and an OIDC SecurityPolicy on Envoy Gateway |
| [mcp-casdoor](https://github.com/vishalk17/mcp-casdoor) | MCP server in Go with OIDC authentication through Casdoor |
| [observability-stack-kubernetes](https://github.com/vishalk17/observability-stack-kubernetes) | Metrics and logging stack for Kubernetes |
| [exploits-analysis](https://github.com/vishalk17/exploits-analysis) | Write-up of a real breach: file upload to root via PwnKit (CVE-2021-4034), reproduced and fixed |

### Open source

- **[Casdoor](https://github.com/casdoor/casdoor)** (IAM / SSO): fixed the official Helm chart's HPA memory metric, which blocked installs with autoscaling enabled. Merged upstream.

### Toolbox

`AWS` `EKS` `Kubernetes` `Helm` `OpenTofu / Terraform` `Ansible` `GitHub Actions` `ArgoCD` `Docker` `Trivy` `Prometheus` `Grafana` `Loki` `Kafka` `MongoDB` `Kamailio` `FreeSWITCH` `RTPEngine` `Go` `Bash` `Python` `Linux`
