"""Parâmetros normatizados do grupo — fonte única da verdade.

Todos os módulos importam daqui. Um estudo que precise desviar de um
padrão deve passar o parâmetro explicitamente na chamada e declarar o
desvio no manuscrito; nunca editar estes valores silenciosamente.

Normatização estabelecida após a auditoria metodológica dos pôsteres
apresentados no congresso da American Epilepsy Society (Denver, 2026).
"""

# --- Pré-processamento ---------------------------------------------------
BANDPASS_HZ = (1.0, 45.0)      # FIR fase zero; gama fora do escopo (EMG)
RESAMPLE_HZ = 200              # fixa a escala temporal das métricas com atraso
REFERENCE = "average"          # referência média comum
NOTCH_HZ = 60                  # rede elétrica (Brasil)
USE_ICA = True                 # limpeza de artefatos por ICA

# --- Épocas e vigilância -------------------------------------------------
EPOCH_SECONDS = 4.0
MIN_EPOCHS = 30                # mínimo por condição (estabilidade wPLI²/PE)
VIGILANCE_CONTROL = True       # estagiamento época a época obrigatório
ANALYSIS_STATE = "wake_eyes_closed"  # estado padrão das análises de repouso

# --- Entropia de permutação ----------------------------------------------
PE_ORDER = 4                   # m; exige N > 5*m! amostras por época
PE_DELAY_SAMPLES = 2           # tau = 2 amostras = 10 ms a 200 Hz

# --- Conectividade ---------------------------------------------------------
BANDS_HZ = {
    "delta": (1.0, 4.0),
    "theta": (4.0, 8.0),
    "alpha": (8.0, 13.0),
    "beta": (13.0, 30.0),
}
PHASE_METRIC = "wpli2_debiased"   # wPLI² debiased (Vinck et al.)
AMPLITUDE_METRIC = "aec_orthogonalized"

# --- Grafos ----------------------------------------------------------------
# Eficiência global/local são sempre reportadas com a força média de
# conectividade como covariável (em grafos densos, E_glob escala com ela).
REPORT_MEAN_STRENGTH_COVARIATE = True
MST_SENSITIVITY = True            # MST (N-1 arestas) como sensibilidade

# --- NNI -------------------------------------------------------------------
# NNI de repouso: um valor por paciente, z referenciado à coorte.
#   NNI = 0.5*z(PE) + 0.5*z(1 - wPLI_theta)
NNI_RESTING_BAND = "theta"
# Índice por evento: z vs. linha de base do próprio evento, média de |z|
# na janela de recuperação.
EVENT_BASELINE_S = (-6.0, -2.0)
EVENT_RECOVERY_S = (0.5, 6.0)
