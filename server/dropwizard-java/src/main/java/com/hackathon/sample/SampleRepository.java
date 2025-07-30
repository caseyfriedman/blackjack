package com.hackathon.sample;

import org.jdbi.v3.sqlobject.statement.SqlQuery;

import java.util.List;

public interface SampleRepository {
    @SqlQuery("SELECT some_data FROM sample")
    List<String> getSomeData();
}
