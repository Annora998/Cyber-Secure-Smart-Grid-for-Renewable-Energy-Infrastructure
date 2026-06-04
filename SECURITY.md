# Security Policy

## Reporting Vulnerabilities

If you discover a security vulnerability in this project, please report it
responsibly by opening a private issue or contacting the maintainer directly.

## Configuration

### Authentication Key

The system authentication key is configured via the environment variable
`SMARTGRID_KEY_HASH`. Set this to the SHA-256 hex digest of your chosen key:

```bash
export SMARTGRID_KEY_HASH=$(echo -n "your-secret-key" | sha256sum | cut -d' ' -f1)
```

If not set, the application falls back to a default development key.
**Never deploy to production without setting this variable.**

### Model Integrity

To enable pickle deserialization integrity checks, set:

```bash
export MODEL_PKL_SHA256=$(sha256sum model.pkl | cut -d' ' -f1)
```

This prevents loading a tampered model file.

## Security Considerations

- **Rate limiting**: Authentication attempts are limited to 5 per session.
- **Timing-safe comparison**: Authentication uses `hmac.compare_digest` to
  prevent timing attacks.
- **Input validation**: Energy data inputs are bounded to valid ranges.
- **Pickle security**: Model files should be verified via hash before loading.
