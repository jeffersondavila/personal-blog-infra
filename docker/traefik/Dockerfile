ARG TRAEFIK_IMAGE=traefik:v3.7.23@sha256:ba775bcc536876fbb0e2ee9953fe5e2d6bc8e8b2c71f35ca5b6fb253e6317745
FROM ${TRAEFIK_IMAGE}
# APK oficiales de Alpine 3.25 main para linux/amd64. OpenSSL sigue en la versión de la base fijada.
RUN --network=none --mount=type=bind,source=apks,target=/offline-apks,readonly \
    cd /offline-apks \
    && set -- ./busybox-1.38.0-r13.apk ./busybox-binsh-1.38.0-r13.apk ./ssl_client-1.38.0-r13.apk \
    && sha256sum "$@" | cmp - SHA256SUMS \
    && apk verify "$@" \
    && apk info -e libcrypto3=3.5.10-r0 libssl3=3.5.10-r0 \
    && apk --no-logfile --repositories-file /dev/null add --no-network --no-cache \
        busybox=1.38.0-r13 busybox-binsh=1.38.0-r13 ssl_client=1.38.0-r13 "$@"
USER 65532:65532
