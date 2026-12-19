from migrova.db.executor import concurrent_index_name


def test_concurrent_index_name_parsing():
    assert concurrent_index_name("CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_a ON t (c)") == "ix_a"
    assert concurrent_index_name('CREATE UNIQUE INDEX CONCURRENTLY "ix_b" ON t (c)') == "ix_b"
    assert concurrent_index_name("CREATE INDEX ix_c ON t (c)") is None
    assert concurrent_index_name("DROP INDEX CONCURRENTLY ix_a") is None
