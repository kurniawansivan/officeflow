#!/usr/bin/env bash
set -euo pipefail

# Backend Python dependencies
cd /workspaces/officeflow/backend
if [ ! -f requirements.txt ]; then
  cat > requirements.txt <<'REQ'
fastapi==0.115.2
uvicorn[standard]==0.30.6
pydantic==2.9.2
pydantic-settings==2.5.2
SQLAlchemy==2.0.44
alembic==1.13.3
psycopg2-binary==2.9.11
passlib[bcrypt]==1.7.4
python-jose==3.3.0`
REQ
fi

python -m pip install -U pip
pip install -r requirements.txt

echo "Post-create complete."
