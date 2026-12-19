FROM mwader/static-ffmpeg:9.0.2-1@sha256:f5d100184884eb3e82b0eb14bb5ebf98da99826ac824989720297fb9ef21c822 AS tools
FROM python:3.12-slim@sha256:a0f57064cbdcd6285fa45f51237ab0b35ea8ebaed06a1f5973e89e19dfb86704
COPY --from=tools /ffmpeg /ffprobe /usr/local/bin/
COPY bootstrap/*.py /work/
COPY fixtures/generate.sh fixtures/manifest.json release/init.py /
RUN ln -s /auth/secret /secret
COPY runtime/build/release/orbit.ndp /payload/orbit.ndp
COPY release/enable.sh /payload/enable.sh
CMD ["python", "/work/seed.py"]
