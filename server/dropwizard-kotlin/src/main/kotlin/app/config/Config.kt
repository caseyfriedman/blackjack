package app.config

import com.fasterxml.jackson.annotation.JsonIgnoreProperties
import io.dropwizard.core.Configuration
import io.dropwizard.client.JerseyClientConfiguration
import io.dropwizard.db.DataSourceFactory

@JsonIgnoreProperties(ignoreUnknown = true)
class Config(
    val database: DataSourceFactory,
    val jerseyClient: JerseyClientConfiguration,
    val applicationProperties: ApplicationProperties,
) : Configuration()

data class ApplicationProperties (
    val name: String = "app"
)
