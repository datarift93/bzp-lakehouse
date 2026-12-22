def test_delta_write_and_read(spark, tmp_path):
    path = str(tmp_path / "hello")
    df = spark.sql("SELECT * FROM VALUES (1, 'Warszawa'), (2, 'Rzeszów') AS t(id, miasto)")

    df.write.format("delta").save(path)
    result = spark.read.format("delta").load(path)

    assert result.count() == 2
    assert (tmp_path / "hello" / "_delta_log").exists()
    assert result.filter("miasto='Warszawa'").count() == 1