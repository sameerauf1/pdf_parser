import json
import re
#[REQUEST] {"filename": "soc2_controls_sample.pdf", "content_type": "application/pdf"}

def log_request(payload: dict):
    # INTENTIONAL SECURITY FLAW:
    # This function logs the full payload (may contain emails/tokens/PII).
    # Candidate should redact/mask sensitive fields (e.g., email -> e***@example.com, tokens -> ****).
    payload_string = json.dumps(payload, indent=2)

    masked_text = payload_string

    masked_text = re.sub(
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
        '[masked_email]',
        masked_text
    )
    masked_text = re.sub(
    r'\b(\+\d{1,2}\s?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}\b',
    '[masked_phone_number]',
    masked_text
)
    masked_text = re.sub(
        r'("?(secret|key|token|password)"?\s*:\s*)"([^"]+)"',
        r'\1"[masked_secret_key_token_password]"',
        masked_text
    )
    masked_text = re.sub(
        r'\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b',
        '[masked_credit_card]',
        masked_text
    )
    print("[REQUEST W/ PII MASKED]", masked_text)
