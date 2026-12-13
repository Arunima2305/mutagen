# Sandbox image for running generated tests: Python, pytest, coverage and the
# evaluation targets' test dependencies. MutaGen runs every container with
# --network none, --user 1000:1000, memory/CPU/pid limits, all capabilities
# dropped, and only the throwaway workspace mounted.
FROM python:3.12-slim

RUN pip install --no-cache-dir "pytest>=7.4" "coverage>=7.4" \
        freezegun "text-unidecode>=1.3" "eth-hash[pycryptodome]>=0.7.0" \
    && useradd --uid 1000 --create-home sandbox

USER 1000:1000
WORKDIR /work
