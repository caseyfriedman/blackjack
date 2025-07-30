package com.hackathon.config;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import jakarta.ws.rs.core.UriBuilder;
import java.net.URI;
import java.util.List;
import java.util.Map;
import java.util.Optional;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class ServiceConfig {

  private String scheme;
  private String host;
  private String token;
  private String secret;
  private Integer port;
  private Map<String, String> paths;
  private Map<String, String> additionalProperties;

  public URI getUriForHost() {
    return getHostUriBuilder().build();
  }

  public URI getUri(final String endpointName) {
    UriBuilder uriBuilder = this.getDefaultUriBuilder(endpointName);

    return uriBuilder.build();
  }

  public URI getUriWithPathVars(final String endpointName, final List<String> pathVariables) {
    UriBuilder uriBuilder = this.getDefaultUriBuilder(endpointName);

    return uriBuilder.build(pathVariables.toArray());
  }

  public Optional<String> getAdditionalProperty(final String propertyName) {
    return Optional.ofNullable(additionalProperties.get(propertyName));
  }

  private UriBuilder getHostUriBuilder() {
    UriBuilder uriBuilder = UriBuilder.fromUri("//" + this.host).scheme(this.scheme);

    if (this.port != null) {
      uriBuilder.port(this.port);
    }

    return uriBuilder;
  }

  private UriBuilder getDefaultUriBuilder(final String endpointName) {
    if (paths == null) {
      throw new RuntimeException(String.format("null paths for Host: %s, endpoint: %s", host, endpointName));
    }
    String path = this.paths.get(endpointName);
    if (path == null) {
      throw new RuntimeException(String.format("invalid endpoint paths for Host: %s, endpoint: %s", host, endpointName));
    }

    return getHostUriBuilder().path(path);
  }
}
