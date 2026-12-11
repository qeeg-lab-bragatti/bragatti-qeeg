# Justificativa dos parâmetros normatizados

Documento vivo: cada parâmetro de `config.py` ganha aqui a sua
justificativa completa, com referências. A tabela-resumo está no README.

## A preencher

- [ ] Filtragem 1–45 Hz e exclusão da gama (contaminação EMG)
- [ ] Reamostragem a 200 Hz e o atraso da entropia de permutação como filtro de escala
- [ ] ICA como etapa obrigatória
- [ ] Mínimo de 30 épocas por condição
- [ ] Controle de vigilância época a época
- [ ] wPLI² debiased vs. PLV/coerência
- [ ] Eficiência global com força média como covariável; MST como sensibilidade
- [ ] As duas operacionalizações do NNI (repouso × por evento) e por que não se misturam
- [ ] Guardrails de auditoria (Tanaka & Sato, *Biology* 2026): ancoragem de entropia na linha de base (a escalada por janela inverte o sinal do efeito peri-espícula); controles por surrogates e reversão temporal para métricas de fluxo/perturbação; ajuste por sexo e vigilância antes de interpretar conectividade estática
