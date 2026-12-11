"""Network Noise Index (NNI).

Repouso: 0.5*z(PE) + 0.5*z(1 - wPLI_theta), um valor por paciente,
z referenciado à coorte.
Por evento: z de PE e wPLI por banda vs. linha de base do próprio
evento; média de |z| na janela de recuperação (+0,5 a +6 s).
"""
