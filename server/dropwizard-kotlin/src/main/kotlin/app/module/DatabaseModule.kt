package com.flourish.externalidentity.modules

import app.config.Config
import com.codahale.metrics.jdbi3.InstrumentedSqlLogger
import com.google.inject.AbstractModule
import com.google.inject.Inject
import com.google.inject.Provider
import com.google.inject.binder.LinkedBindingBuilder
import io.dropwizard.db.DataSourceFactory
import io.dropwizard.jdbi3.JdbiFactory
import io.dropwizard.core.setup.Environment
import org.jdbi.v3.core.Jdbi
import org.jdbi.v3.core.kotlin.KotlinPlugin
import org.jdbi.v3.sqlobject.kotlin.KotlinSqlObjectPlugin

class DatabaseModule : AbstractModule() {

    override fun configure() {
        binder().run {
            bind(Jdbi::class.java).toSingletonProvider { environment, config ->
                JdbiFactory().buildWithConventions(environment, config.database)
            }
        }
    }
}

fun JdbiFactory.buildWithConventions(environment: Environment, dataSourceFactory: DataSourceFactory): Jdbi {
    return this.build(environment, dataSourceFactory, "db").run {
        this.registerArrayType(String::class.java, "text")
        this.registerArrayType(String::class.java, "varchar")

        this.setSqlLogger(InstrumentedSqlLogger(environment.metrics()))

//        this.installPlugin(Jackson2Plugin())
        this.installPlugin(KotlinPlugin())
        this.installPlugin(KotlinSqlObjectPlugin())
    }
}

fun <T : Any> LinkedBindingBuilder<T>.toSingletonProvider(init: (environment: Environment, config: Config) -> T) {
    this.toProvider(EnvironmentProvider(init)).asEagerSingleton()
}

class EnvironmentProvider<T>(private val init: (environment: Environment, config: Config) -> T) : Provider<T> {

    @Inject
    var environment: Environment? = null

    @Inject
    var config: Config? = null

    override fun get(): T {
        environment?.let { nonNullEnvironment ->
            config?.let { nonNullConfig ->
                return init(nonNullEnvironment, nonNullConfig)
            }
        } ?: throw IllegalStateException("EnvironmentProvider should've been injected with Environment and Config")
    }
}
