#!/usr/bin/env python3
"""Genera un perfil iOS que instala SOLO el certificado público de mitmproxy."""
from pathlib import Path
import plistlib
import uuid
import sys

cert_path = Path.home() / ".mitmproxy" / "mitmproxy-ca-cert.pem"
out_path = Path(__file__).resolve().parent / "ios-trust-ca.mobileconfig"

if not cert_path.is_file():
    sys.exit(
        "No encuentro la CA: ~/.mitmproxy/mitmproxy-ca-cert.pem\n"
        "Inicia primero el proxy con bash start.sh, espera unos segundos y detenlo."
    )

cert = cert_path.read_bytes()
if b"BEGIN CERTIFICATE" not in cert:
    sys.exit("El archivo no parece ser un certificado PEM válido.")

payload_uuid = str(uuid.uuid4()).upper()
profile_uuid = str(uuid.uuid4()).upper()
payload = {
    "PayloadType": "com.apple.security.root",
    "PayloadVersion": 1,
    "PayloadIdentifier": "local.mitmproxy.rootca",
    "PayloadUUID": payload_uuid,
    "PayloadDisplayName": "CA de pruebas HTTPS (mitmproxy)",
    "PayloadDescription": "Instala la CA pública para pruebas en una red propia.",
    "PayloadCertificateFileName": "mitmproxy-ca-cert.pem",
    "PayloadContent": cert,
}
profile = {
    "PayloadType": "Configuration",
    "PayloadVersion": 1,
    "PayloadIdentifier": "local.mitmproxy.ios.profile",
    "PayloadUUID": profile_uuid,
    "PayloadDisplayName": "CA de pruebas HTTPS",
    "PayloadDescription": "Certificado raíz público para el proxy de pruebas.",
    "PayloadOrganization": "Local testing",
    "PayloadRemovalDisallowed": False,
    "PayloadContent": [payload],
}
with out_path.open("wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML, sort_keys=False)
print(f"Perfil creado: {out_path}")
print("Instala el perfil en iPhone y activa manualmente la confianza raíz.")
