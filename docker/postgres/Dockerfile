# PostgreSQL 17.11 sobre el OCI de Task032 I9, verificado antes de configurar el contexto.
# El contexto pg_i9 se suministra por digest desde el paquete de insumos.
FROM pg_i9
USER root
RUN --mount=type=bind,source=apks,target=/offline-apks,readonly \
    cd /offline-apks \
    && sha256sum -c SHA256SUMS \
    && apk verify krb5-libs-1.22.3-r0.apk libxslt-1.1.43-r4.apk libxml2-2.13.9-r3.apk \
    && apk --no-logfile add --no-network --no-cache \
        krb5-libs=1.22.3-r0 libxslt=1.1.43-r4 libxml2=2.13.9-r3 \
        /offline-apks/krb5-libs-1.22.3-r0.apk \
        /offline-apks/libxslt-1.1.43-r4.apk \
        /offline-apks/libxml2-2.13.9-r3.apk
USER postgres
