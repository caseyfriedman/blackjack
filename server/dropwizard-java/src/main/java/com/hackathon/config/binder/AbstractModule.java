package com.hackathon.config.binder;

import com.hackathon.config.Config;
import io.dropwizard.core.setup.Bootstrap;
import io.dropwizard.core.setup.Environment;
import ru.vyarus.dropwizard.guice.module.support.DropwizardAwareModule;

public abstract class AbstractModule extends DropwizardAwareModule<Config> {

    Environment environment;
    Config config;
    Bootstrap bootstrap;

    @Override
    protected void configure() {
        environment = environment();
        config = configuration();
        bootstrap = bootstrap();

        configureImpl();
    }

    abstract void configureImpl();
}
