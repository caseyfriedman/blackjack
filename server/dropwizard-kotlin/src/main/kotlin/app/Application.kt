package app

import com.fasterxml.jackson.module.kotlin.KotlinModule
import app.config.Config
import app.module.EnvironmentModule
import app.module.ServiceModule
import com.fasterxml.jackson.annotation.JsonInclude
import com.fasterxml.jackson.databind.DeserializationFeature
import com.fasterxml.jackson.databind.SerializationFeature
import com.fasterxml.jackson.datatype.jsr310.JavaTimeModule
import com.flourish.externalidentity.modules.DatabaseModule
import com.google.inject.Module
import io.dropwizard.assets.AssetsBundle
import io.dropwizard.configuration.EnvironmentVariableSubstitutor
import io.dropwizard.configuration.SubstitutingSourceProvider
import io.dropwizard.forms.MultiPartBundle
import io.dropwizard.core.setup.Bootstrap
import io.dropwizard.core.setup.Environment
import ru.vyarus.dropwizard.guice.GuiceBundle

open class Application : io.dropwizard.core.Application<Config>() {

    companion object {
//        private val log = logger()

        // We default this to `unknown` because when running from `gradle run` or via
        // intellij the application hasn't been packaged into a `jar` yet and so the
        // manifest information will not be available
        val manifestVersion = Application::class.java.`package`.implementationVersion ?: "unknown"
    }

    override fun getName(): String = "app"

    override fun initialize(bootstrap: Bootstrap<Config>) {
        bootstrap.run {
            addBundle(
                GuiceBundle.builder()
                    .enableAutoConfig(*getAutoConfigPackages())
                    .modules(*modules().toTypedArray())
                    .searchCommands()
//                    .extensions(*extensions().map { it.java }.toTypedArray())
                    .build()
            )

            // Enable variable substitution with environment variables
            this.configurationSourceProvider = SubstitutingSourceProvider(
                this.configurationSourceProvider,
                EnvironmentVariableSubstitutor(false, true)
            )

            addBundle(MultiPartBundle())

            addBundle(
                AssetsBundle(
                    "/META-INF/resources/webjars/swagger-ui/5.17.14",
                    "/swagger/swagger-ui",
                    null,
                    "swagger-ui"
                )
            )
            addBundle(
                AssetsBundle(
                    "/swagger",
                    "/swagger",
                    "index.html",
                    "swagger"
                )
            )

            bootstrap.objectMapper = objectMapper
                .registerModule(KotlinModule.Builder().build())
                .registerModule(JavaTimeModule())
                .setSerializationInclusion(JsonInclude.Include.NON_NULL)
                .enable(DeserializationFeature.USE_BIG_DECIMAL_FOR_FLOATS)
                .disable(
                    DeserializationFeature.READ_DATE_TIMESTAMPS_AS_NANOSECONDS,
                    DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES
                )
                .disable(
                    SerializationFeature.WRITE_DATE_TIMESTAMPS_AS_NANOSECONDS,
                    SerializationFeature.WRITE_DATES_AS_TIMESTAMPS
                )
        }
    }

    override fun run(configuration: Config?, environment: Environment?) {
    }



    protected open fun modules(): List<Module> = listOf(
        EnvironmentModule(),
        DatabaseModule(),
        ServiceModule(),
    )

    override fun onFatalError(t: Throwable?) {
//        if (t !is WhatIfCommand.WhatIfAbort) {
//            log.error("Error while running application command", t)
//        }
        super.onFatalError(t)
    }

    protected open fun getAutoConfigPackages(): Array<String> {
        return arrayOf("app.api", "app.cli")
    }

    protected open fun extensions(): List<Class<*>?>? {
        return java.util.List.of()
    }

}
