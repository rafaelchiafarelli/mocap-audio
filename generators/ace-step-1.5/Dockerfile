FROM nvidia/cuda:12.8.1-cudnn-devel-ubuntu24.04@sha256:24c8e3581ea6330038b0d374920721983312627f8adbfcf390bdb4b399d280ed

ENV DEBIAN_FRONTEND=noninteractive \
    UV_COMPILE_BYTECODE=1 \
    PYTHONUNBUFFERED=1

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl ffmpeg git \
    && rm -rf /var/lib/apt/lists/*

RUN curl -LsSf https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"

WORKDIR /app
RUN git init \
    && git remote add origin https://github.com/ace-step/ACE-Step-1.5.git \
    && git fetch --depth 1 origin ca1e85fe9430179831e6bc6be790c332190a3866 \
    && git checkout FETCH_HEAD

COPY uv.lock /app/uv.lock
RUN uv python install 3.12 \
    && uv sync --python 3.12 --locked --no-dev

COPY run_pilot.py /app/run_pilot.py

ENTRYPOINT ["uv", "run", "python", "/app/run_pilot.py"]
