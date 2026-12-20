# Proxy HTTPS Android → iPhone (cliente)

## Arquitectura
- Android ejecuta Termux + mitmproxy y aloja el proxy.
- iPhone se conecta al mismo Wi‑Fi/LAN, instala el perfil CA y configura el proxy Wi‑Fi manual.
- La CA privada permanece en Android; el perfil contiene únicamente el certificado público.

## Requisitos
- Android con Termux actualizado.
- Android y iPhone en la misma red local (o una red con conectividad entre ambos).
- Python disponible en Termux.

## Instalación
```bash
git clone https://github.com/isaacmtz123490po-arch/ios-https-ca-proxy.git
cd ios-https-ca-proxy
bash install.sh
```

## Crear el certificado y el perfil
1. Ejecuta `bash start.sh`.
2. Espera unos segundos para que mitmproxy cree su CA.
3. Detén el proceso con Ctrl+C.
4. Ejecuta:
```bash
.venv/bin/python make_profile.py
```
5. Transfiere `ios-trust-ca.mobileconfig` al iPhone e instálalo desde Ajustes.
6. En iPhone, ve a Ajustes → General → Información → Ajustes de confianza de certificados y activa la confianza total para la CA instalada.

## Iniciar el proxy
```bash
bash start.sh
```
Puerto alternativo:
```bash
bash start.sh 8888
```

## Configurar el iPhone
En los ajustes de Wi‑Fi de la red conectada:
- Configurar proxy → Manual
- Servidor: dirección IP local del Android
- Puerto: `8080` (o el puerto que hayas elegido)
- Autenticación: desactivada

Obtén la IP local del Android con:
```bash
ip -4 addr
```
Busca la dirección de la interfaz Wi‑Fi (a menudo `wlan0`). No uses `127.0.0.1`.

## Seguridad y límites importantes
- `start.sh` liga el proxy a `0.0.0.0` para aceptar conexiones de la LAN. Úsalo solo en una red confiable; cualquiera que alcance el puerto podría intentar usar el proxy. Detén el proceso al terminar.
- Esto no incorpora ni desactiva certificate pinning.
- Una CA instalada no garantiza que todas las apps acepten el proxy. Apps con pinning, mTLS, QUIC o conexiones que ignoran el proxy pueden no ser inspeccionables.
- Frida no se integra dentro de un certificado. En iPhone sin jailbreak no puede instrumentar arbitrariamente apps ya instaladas; no se incluye bypass.
- El perfil no configura automáticamente el proxy Wi‑Fi; esa parte se configura manualmente en iPhone.
- No compartas `~/.mitmproxy/mitmproxy-ca.pem`: contiene la clave privada de la CA. Comparte únicamente el `.mobileconfig` generado.
- Úsalo solo en dispositivos, apps y redes propios o con autorización.

## Diagnóstico
Si el iPhone no conecta:
1. Confirma que ambos dispositivos están en la misma LAN.
2. Confirma que el proxy sigue ejecutándose en Android.
3. Revisa que el puerto configurado coincida.
4. Comprueba que Android no esté aislado por la red Wi‑Fi o firewall.
5. Recuerda que el tráfico de datos móviles del iPhone no pasa por el proxy Wi‑Fi.
