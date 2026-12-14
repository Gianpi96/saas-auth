"""
tests/test_migrations.py
────────────────────────
Intervento 2026-12-14 (debito D1): lo schema "public" nasce dalle migrazioni Alembic,
non da Base.metadata.create_all() all'avvio dell'app.

Ogni test lavora su un database PostgreSQL nuovo e vuoto, creato e cancellato dal test,
sullo stesso server di TEST_DATABASE_URL. Richiede PostgreSQL reale: marker "integration".
"""
import os
import socket
import subprocess
import sys
import time
import urllib.request
import uuid
from pathlib import Path

import pytest
from alembic.autogenerate import compare_metadata
from alembic.migration import MigrationContext
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import make_url

pytestmark = pytest.mark.integration

ROOT = Path(__file__).resolve().parent.parent
BASE_URL = make_url(
    os.getenv("TEST_DATABASE_URL", "postgresql+asyncpg://postgres:postgres@localhost:5432/saas_auth_test")
).set(drivername="postgresql+psycopg2")

# Tabelle che devono esistere nello schema public. permissions e role_permissions
# vivono negli schemi dei tenant (DDL in tenant_service.py), MAI in public.
TABELLE_PUBLIC = {"tenants", "refresh_tokens", "alembic_version"}


@pytest.fixture
def db_vuoto():
    """Crea un database vuoto, ne restituisce l'URL sincrono, lo cancella alla fine."""
    nome = f"saas_auth_mig_{uuid.uuid4().hex[:8]}"
    admin = create_engine(BASE_URL.set(database="postgres"), isolation_level="AUTOCOMMIT")
    with admin.connect() as c:
        c.execute(text(f'CREATE DATABASE "{nome}"'))
    url = BASE_URL.set(database=nome)
    try:
        yield url
    finally:
        with admin.connect() as c:
            c.execute(text(
                "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = :n"
            ), {"n": nome})
            c.execute(text(f'DROP DATABASE IF EXISTS "{nome}"'))
        admin.dispose()


def _env_per(url) -> dict:
    env = dict(os.environ)
    env["SYNC_DATABASE_URL"] = url.render_as_string(hide_password=False)
    env["DATABASE_URL"] = url.set(drivername="postgresql+asyncpg").render_as_string(hide_password=False)
    return env


def _alembic(url, *args):
    return subprocess.run(
        [sys.executable, "-m", "alembic", *args], cwd=ROOT, env=_env_per(url),
        capture_output=True, text=True, timeout=120,
    )


def _tabelle_public(url) -> set:
    eng = create_engine(url)
    try:
        return set(inspect(eng).get_table_names(schema="public"))
    finally:
        eng.dispose()


def test_upgrade_head_da_database_vuoto_crea_lo_schema_public(db_vuoto):
    r = _alembic(db_vuoto, "upgrade", "head")
    assert r.returncode == 0, r.stdout + r.stderr
    assert _tabelle_public(db_vuoto) == TABELLE_PUBLIC


def test_schema_migrato_coincide_con_i_modelli(db_vuoto):
    """Nessuna differenza tra migrazioni e modelli per le tabelle dello schema public."""
    r = _alembic(db_vuoto, "upgrade", "head")
    assert r.returncode == 0, r.stdout + r.stderr
    from app.config.database import Base
    from app.models import refresh_token, tenant  # noqa: F401

    eng = create_engine(db_vuoto)
    try:
        with eng.connect() as conn:
            ctx = MigrationContext.configure(conn, opts={
                "include_schemas": True,
                "include_object": lambda obj, name, type_, reflected, compare_to:
                    type_ != "table" or getattr(obj, "schema", None) == "public",
            })
            diff = compare_metadata(ctx, Base.metadata)
    finally:
        eng.dispose()
    assert [d for d in diff if not _stesso_enum(d)] == [], diff


def _stesso_enum(d) -> bool:
    """Falso positivo noto di Alembic: un ENUM in schema public riletto dal DB perde lo schema.
    Ignorato SOLO se nome e valori coincidono; qualunque altra differenza resta un errore."""
    if not (isinstance(d, list) and len(d) == 1 and d[0][0] == "modify_type"):
        return False
    old, new = d[0][5], d[0][6]
    return (getattr(old, "name", None) == getattr(new, "name", None) is not None
            and list(getattr(old, "enums", [])) == list(getattr(new, "enums", [])))


def test_downgrade_base_e_di_nuovo_upgrade(db_vuoto):
    """Il rollback della migrazione funziona e si puo' riapplicare."""
    assert _alembic(db_vuoto, "upgrade", "head").returncode == 0
    r = _alembic(db_vuoto, "downgrade", "base")
    assert r.returncode == 0, r.stdout + r.stderr
    assert _tabelle_public(db_vuoto) == {"alembic_version"}
    assert _alembic(db_vuoto, "upgrade", "head").returncode == 0
    assert _tabelle_public(db_vuoto) == TABELLE_PUBLIC


def _porta_libera() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def test_avvio_app_non_crea_tabelle(db_vuoto):
    """L'avvio dell'app non tocca lo schema: lo fanno solo le migrazioni (00 §5)."""
    porta = _porta_libera()
    proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", str(porta)],
        cwd=ROOT, env=_env_per(db_vuoto), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
    )
    try:
        scadenza = time.time() + 40
        while True:
            assert proc.poll() is None, proc.stdout.read().decode(errors="replace")[-2000:]
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{porta}/health", timeout=2) as resp:
                    assert resp.status == 200
                    break
            except OSError:
                assert time.time() < scadenza, "l'app non ha risposto su /health"
                time.sleep(0.5)
    finally:
        proc.terminate()
        proc.wait(timeout=15)
    assert _tabelle_public(db_vuoto) == set()
