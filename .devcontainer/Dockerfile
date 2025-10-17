FROM mcr.microsoft.com/devcontainers/python:3.12

# OS deps + Postgres + passwordless sudo
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    sudo postgresql postgresql-contrib postgresql-client postgresql-common \
    curl git build-essential ca-certificates \
 && usermod -aG sudo vscode \
 && echo "vscode ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/90-vscode \
 && chmod 0440 /etc/sudoers.d/90-vscode

# Node 22 (no pnpm, no yarn)
RUN curl -fsSL https://deb.nodesource.com/setup_22.x | bash - \
 && apt-get install -y --no-install-recommends nodejs \
 && rm -rf /var/lib/apt/lists/*
