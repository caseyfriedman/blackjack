package com.hackathon;

import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.SerializationFeature;
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule;
import com.hackathon.config.Config;
import com.hackathon.config.binder.DbModule;
import com.hackathon.config.binder.ResourceModule;
import com.hackathon.config.binder.ServiceModule;
import io.dropwizard.assets.AssetsBundle;
import io.dropwizard.configuration.EnvironmentVariableSubstitutor;
import io.dropwizard.configuration.SubstitutingSourceProvider;
import io.dropwizard.forms.MultiPartBundle;
import io.dropwizard.core.setup.Bootstrap;
import io.dropwizard.core.setup.Environment;
import ru.vyarus.dropwizard.guice.GuiceBundle;


public class Application extends io.dropwizard.core.Application<Config> {

  @Override
  public String getName() {
    return "HACKATHON";
  }

  @Override
  public void initialize(final Bootstrap<Config> bootstrap) {
    bootstrap.addBundle(
            GuiceBundle.builder()
                    .enableAutoConfig("com.hackathon")
                    .modules(
                            new DbModule(),
                            new ServiceModule(),
                            new ResourceModule())
                    .searchCommands()
                    .build());

    // Enable variable substitution with environment variables
    bootstrap.setConfigurationSourceProvider(
            new SubstitutingSourceProvider(
                    bootstrap.getConfigurationSourceProvider(),
                    new EnvironmentVariableSubstitutor(false, true)));
    bootstrap.addBundle(new MultiPartBundle());
    bootstrap.addBundle(
            new AssetsBundle(
                    "/META-INF/resources/webjars/swagger-ui/5.17.14",
                    "/swagger/swagger-ui",
                    null,
                    "swagger-ui"));
    bootstrap.addBundle(new AssetsBundle("/swagger", "/swagger", "index.html", "swagger"));
    bootstrap
            .getObjectMapper()
            .registerModule(new JavaTimeModule())
            .setSerializationInclusion(JsonInclude.Include.NON_NULL)
            .disable(DeserializationFeature.READ_DATE_TIMESTAMPS_AS_NANOSECONDS)
            .disable(
                    SerializationFeature.WRITE_DATE_TIMESTAMPS_AS_NANOSECONDS,
                    SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);
  }

  @Override
  public void run(final Config config, final Environment env) {}
}
