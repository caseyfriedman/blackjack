package com.hackathon.config.binder;

import com.hackathon.sample.SampleRepository;
import io.dropwizard.db.DataSourceFactory;
import io.dropwizard.jdbi3.JdbiFactory;
import org.jdbi.v3.core.Jdbi;

public class DbModule extends AbstractModule {
  @Override
  protected void configureImpl() {
    DataSourceFactory dataSourceFactory = config.getDataSourceFactory();
    final JdbiFactory factory = new JdbiFactory();
    final Jdbi jdbi = factory.build(environment, dataSourceFactory, "db");

    final SampleRepository sampleRepository = jdbi.onDemand(SampleRepository.class);
    bind(SampleRepository.class).toInstance(sampleRepository);
  }
}
