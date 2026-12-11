# bragatti-qeeg

**Pipeline normatizado de EEG quantitativo (qEEG) para pesquisa em epilepsia e neurofisiologia clínica.**

Este repositório contém o núcleo de processamento e análise usado, de forma
idêntica e versionada, nos estudos do grupo. A normatização nasceu de uma
auditoria metodológica completa (pôsteres apresentados no congresso da
American Epilepsy Society, Denver, 2026): cada parâmetro abaixo é fixo,
explícito no código e justificado — porque parâmetros implícitos e variáveis
entre análises foram a principal fonte de irreprodutibilidade identificada
nessa auditoria.

> **Código de pesquisa.** Sem garantia de suporte. Não é um dispositivo
> médico e não deve ser usado para decisões clínicas individuais.
> **Nenhum dado de paciente** é distribuído neste repositório; os exemplos
> usam apenas dados sintéticos.

## Parâmetros normatizados (padrões do grupo)

| Etapa | Parâmetro | Valor normatizado | Justificativa |
|---|---|---|---|
| Aquisição/montagem | Canais | 19 (10–20) ou mais; referência média comum | Comparabilidade entre centros e com a literatura; referência média declarada porque afeta métricas de fase |
| Filtragem | Passa-banda | **1–45 Hz** (FIR fase zero) | Acima de ~20 Hz a potência de couro cabeludo é dominada por EMG; gama fora do escopo em EEG de rotina |
| Reamostragem | Taxa | **200 Hz** | Fixa a escala temporal de todas as métricas dependentes de atraso (PE) |
| Artefatos | Método | ICA + rejeição de épocas | Sem ICA, métricas de conectividade e entropia absorvem artefato muscular/ocular |
| Épocas | Comprimento / mínimo | 4 s; **N ≥ 30 épocas** por condição | Estimadores de fase (wPLI²) e entropia exigem N mínimo para estabilidade |
| Vigilância | Controle | Estagiamento época a época; análise restrita a vigília de olhos fechados (ou estado declarado) | A maior parte do "repouso de olhos fechados" é sonolência; sem controle, efeitos de grupo podem ser efeitos de estado |
| Entropia de permutação | Ordem / atraso | **m = 4, τ = 2 amostras** (10 ms a 200 Hz) | N > 5·m! satisfeito; τ é filtro de escala e precisa ser declarado e fixo |
| Conectividade de fase | Métrica | **wPLI² debiased**, por banda (δ, θ, α, β), 171 pares em 19 canais | Robusta a condução de volume; versão debiased remove viés de N de épocas |
| Conectividade de amplitude | Métrica | AEC ortogonalizada | Remove vazamento de lag zero (com a ressalva de interações fantasma) |
| Grafos | Eficiência global/local | Sempre reportadas **com a força média de conectividade como covariável** | Em grafos densos ponderados, E_glob escala com a força média — sem o ajuste, "topologia" pode ser só "mais conexão" |
| Grafos | Alternativa sem limiar | MST (N−1 arestas) como análise de sensibilidade | Evita limiares arbitrários de binarização |
| NNI de repouso | Fórmula | ½·z(PE) + ½·z(1 − wPLIθ), um valor por paciente, z referenciado à coorte | Operacionalização pré-especificada; não confundir com o índice por evento |
| Índice por evento | Fórmula | z de PE e wPLI por banda vs. linha de base do próprio evento; média de \|z\| na janela de recuperação +0,5 a +6 s | Um valor por evento; mede perturbação e recuperação da rede de fundo |

Qualquer desvio destes padrões num estudo específico deve ser declarado no
manuscrito e registrado como parâmetro explícito na chamada das funções —
nunca como edição silenciosa do código.

## Estrutura do repositório

```
bragatti-qeeg/
├── src/bragatti_qeeg/
│   ├── __init__.py
│   ├── config.py          # parâmetros normatizados (fonte única da verdade)
│   ├── preprocessing.py   # filtragem, reamostragem, referência, ICA
│   ├── vigilance.py       # estagiamento época a época
│   ├── entropy.py         # entropia de permutação
│   ├── connectivity.py    # wPLI² debiased, AEC ortogonalizada
│   ├── graph.py           # eficiência global/local, λ₂, MST
│   └── nni.py             # NNI de repouso e índice por evento
├── tests/                 # testes com dados sintéticos
├── examples/              # exemplo mínimo ponta a ponta (sintético)
├── docs/
│   └── parametros.md      # justificativa detalhada de cada parâmetro
├── CITATION.cff           # como citar (DOI via Zenodo a cada release)
├── LICENSE                # MIT
└── README.md
```

Os scripts de cada estudo (desenho, desfechos, análises específicas) vivem
em repositórios próprios, separados, que importam este núcleo — o núcleo
público não contém hipóteses nem dados de nenhum estudo em andamento.

## Como citar

Cite a **versão** usada na análise (tag do repositório / DOI do Zenodo),
não apenas o repositório:

> Bragatti, J. A. et al. *bragatti-qeeg: pipeline normatizado de EEG
> quantitativo* (versão X.Y.Z). Zenodo. DOI: [a atribuir no primeiro release]

## Licença

MIT — ver [LICENSE](LICENSE).
