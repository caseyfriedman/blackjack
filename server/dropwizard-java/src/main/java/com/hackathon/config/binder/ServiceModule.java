package com.hackathon.config.binder;

import com.hackathon.sample.DefaultSampleService;
import com.hackathon.sample.SampleService;

import jakarta.inject.Singleton;

public class ServiceModule extends AbstractModule {

    @Override
    protected void configureImpl() {
        bind(SampleService.class).to(DefaultSampleService.class).in(Singleton.class);
    }
}
