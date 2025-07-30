package com.hackathon.sample;

public class DefaultSampleService implements SampleService {
    @Override
    public String toUpperCase(final String input) {
        return input.toUpperCase();
    }
}
