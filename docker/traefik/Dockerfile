ARG TRAEFIK_IMAGE=traefik:v3.7.17@sha256:f4bb143d1135a579b630ed491e17ec50f6f7c9c6a30585ff3d385471d2a86f5a
FROM ${TRAEFIK_IMAGE}
# v3.7.17 se compila con Go 1.27.3. Alpine 3.24.4 ya incluye libcrypto3 y libssl3 fijadas.
# El pin exacto impide que una base diferente cambie los paquetes admitidos.
RUN apk add --no-cache libcrypto3=3.5.9-r0 libssl3=3.5.9-r0
USER 65532:65532
