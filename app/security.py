from flask import request

def apply_security_headers(app):
    # CSP mínima segura (ajusta si agregas JS externos)
    csp = "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self';"

    @app.after_request
    def set_headers(resp):
        resp.headers['X-Frame-Options'] = 'DENY'
        resp.headers['X-Content-Type-Options'] = 'nosniff'
        resp.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        resp.headers['Content-Security-Policy'] = csp
        # HSTS solo si vas detrás de HTTPS real
        if request.is_secure:
            resp.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        return resp
