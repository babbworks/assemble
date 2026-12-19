# Assemble provider

Bonjour subprocess provider: `bonjour connect assemble
--provider-kind subprocess --provider-command "python3 provider.py"`.
Backend env: ASSEMBLE_BACKEND_URL, ASSEMBLE_BACKEND_TOKEN.
Unmapped paths refuse; backend failure returns unknown, never
success. Assemble service validation grows here; Stream log stays
authority.
