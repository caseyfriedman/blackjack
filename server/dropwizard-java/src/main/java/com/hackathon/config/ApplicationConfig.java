package com.hackathon.config;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.Map;
import java.util.Optional;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class ApplicationConfig {

  private Map<String, String> properties;

  public Optional<String> getProperty(final String propertyName) {
    return Optional.ofNullable(properties.get(propertyName));
  }
}
