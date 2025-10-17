#!/usr/bin/env bash
set -euo pipefail

PGVER=$(ls /usr/lib/postgresql 2>/dev/null | sort -V | tail -n1)
if [ -z "${PGVER:-}" ]; then
  echo "PostgreSQL not found." >&2
  exit 1
fi

# Create cluster if missing
if ! sudo pg_lsclusters | awk 'NR>1{print $1,$2}' | grep -qE "^${PGVER}\s+main$"; then
  echo "Creating PostgreSQL cluster ${PGVER}/main..."
  sudo pg_createcluster "$PGVER" main --start
fi

CONF="/etc/postgresql/${PGVER}/main/postgresql.conf"
HBA="/etc/postgresql/${PGVER}/main/pg_hba.conf"

sudo sed -i "s/^#\?listen_addresses.*/listen_addresses = '*'/" "$CONF"
sudo grep -qE '^host\s+all\s+all\s+127\.0\.0\.1/32\s+md5' "$HBA" || echo "host all all 127.0.0.1/32 md5" | sudo tee -a "$HBA" >/dev/null
sudo grep -qE '^host\s+all\s+all\s+::1/128\s+md5' "$HBA" || echo "host all all ::1/128 md5" | sudo tee -a "$HBA" >/dev/null

# Start or reload cluster
if ! sudo pg_lsclusters | awk -v v="$PGVER" '$1==v && $2=="main"{print $4}' | grep -q online; then
  sudo pg_ctlcluster "$PGVER" main start
else
  sudo pg_ctlcluster "$PGVER" main reload
fi

# Create role/db
if ! sudo -u postgres psql -tc "SELECT 1 FROM pg_roles WHERE rolname='app'" | grep -q 1; then
  sudo -u postgres psql -c "CREATE ROLE app LOGIN PASSWORD 'app';"
fi
if ! sudo -u postgres psql -tc "SELECT 1 FROM pg_database WHERE datname='officeflow'" | grep -q 1; then
  sudo -u postgres psql -c "CREATE DATABASE officeflow OWNER app;"
fi

echo "PostgreSQL ready at localhost:5432 (db=officeflow, user=app, pass=app)"
