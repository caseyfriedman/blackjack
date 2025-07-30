package com.hackathon.config.binder;

import com.codahale.metrics.MetricRegistry;
import com.codahale.metrics.jersey2.InstrumentedResourceMethodApplicationListener;

public class ResourceModule extends AbstractModule {
    @Override
    protected void configureImpl() {
        environment
                .jersey()
                .register(new InstrumentedResourceMethodApplicationListener(new MetricRegistry()));
    }
}
