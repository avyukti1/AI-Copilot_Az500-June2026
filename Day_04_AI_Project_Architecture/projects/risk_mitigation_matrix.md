# Risk Mitigation Matrix

| Risk | Probability | Impact | Signal | Mitigation | Owner |
|---|---|---|---|---|---|
| Ingress misconfiguration | Medium | High | 5xx spike | Blue-green deployment and smoke tests | SRE |
| Secret rotation gap | Medium | High | Failed pod startup | Managed identity and preflight validation | Platform |
| Slow rollback | Low | High | Release exceeds rollback SLO | Automated rollback runbook | Release Manager |
| Poor stakeholder alignment | Medium | Medium | Repeated scope changes | Twice-weekly architecture review | Engineering Manager |

