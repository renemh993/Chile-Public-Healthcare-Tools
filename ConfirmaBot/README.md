# ConfirmaBot
Healthcare appointment confirmation and attendance management for Chilean primary care.

The original application supports appointment communications, confirmations and operational workflows. A reviewed May 2026 snapshot contains 41,818 lines of Python. Only independent normalization utilities extracted from that snapshot are currently published here; this is not the full application.

## Public component
- `normalization.py`: text, date and time normalization for heterogeneous scheduling inputs.
- Run tests from repository root: `python -m unittest discover -s tests -v`.

Production messaging, authentication, patient information and local integrations are deliberately excluded pending privacy, security and rights review.

## Español
Herramienta de apoyo a la confirmación de horas y gestión del ausentismo. La publicación inicial contiene utilidades del código original, no el sistema completo.
