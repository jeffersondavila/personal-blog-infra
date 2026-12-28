# PostgreSQL 17.11 sobre el OCI de Task032 I9, verificado antes de configurar el contexto.
# El contexto pg_i9 se suministra por digest desde el paquete de insumos.
FROM pg_i9
USER root
# La actualizacion de busybox crea klogd y /etc/shadow guarda el dia de la construccion.
# Se fija en 20781, el dia de SOURCE_DATE_EPOCH. cmp exige que nada mas haya cambiado.
RUN --network=none --mount=type=bind,source=apks,target=/offline-apks,readonly \
    cd /offline-apks \
    && sha256sum -c SHA256SUMS \
    && set -- \
        ./busybox-1.37.0-r35.apk ./busybox-binsh-1.37.0-r35.apk ./ssl_client-1.37.0-r35.apk \
        ./krb5-libs-1.22.5-r0.apk ./libxml2-2.13.9-r5.apk ./libxslt-1.1.43-r4.apk \
        ./libcrypto3-3.5.10-r0.apk ./libssl3-3.5.10-r0.apk \
    && apk verify "$@" \
    && shadow="$(cat /etc/shadow)" \
    && apk --no-logfile --repositories-file /dev/null add --no-network --no-cache \
        busybox=1.37.0-r35 busybox-binsh=1.37.0-r35 ssl_client=1.37.0-r35 \
        krb5-libs=1.22.5-r0 libxml2=2.13.9-r5 libxslt=1.1.43-r4 \
        libcrypto3=3.5.10-r0 libssl3=3.5.10-r0 "$@" \
    && sed -i 's/^klogd:!:[0-9][0-9]*:0:99999:7:::$/klogd:!:20781:0:99999:7:::/' /etc/shadow \
    && printf '%s\nklogd:!:20781:0:99999:7:::\n' "$shadow" | cmp - /etc/shadow
USER postgres
