import io.swagger.v3.plugins.gradle.tasks.ResolveTask

val kotlinVersion: String by project
val logbackVersion: String by project
val dropwizardVersion: String by project
val dropwizardMetricsVersion: String by project
val junitVersion: String by project
val mockitoVersion: String by project
val kotestVersion: String by project
val swaggerCoreVersion: String by project

plugins {
    id("application")
    kotlin("jvm") version "2.1.0"
    id("org.jetbrains.kotlin.plugin.serialization") version "2.1.0"
    id("io.swagger.core.v3.swagger-gradle-plugin") version "2.2.23"
}

group = "app"
version = "0.0.1"


application {
    mainClass.set("app.ApplicationKt")
}

repositories {
    mavenCentral()
}

dependencies {
    implementation("org.jetbrains.kotlin:kotlin-stdlib-jdk8")
    implementation("org.jetbrains.kotlin:kotlin-reflect")
    implementation("com.fasterxml.jackson.module:jackson-module-kotlin:2.10.3")

    implementation(platform("ru.vyarus.guicey:guicey-bom:7.1.4"))
    implementation("ru.vyarus:dropwizard-guicey")
    implementation("ru.vyarus.guicey:guicey-jdbi3")
    implementation("org.flywaydb:flyway-core:9.22.1")

    implementation("ch.qos.logback:logback-classic:$logbackVersion")
    testImplementation("org.jetbrains.kotlin:kotlin-test-junit:$kotlinVersion")

    // Dropwizard
    implementation("io.dropwizard:dropwizard-core:$dropwizardVersion")
    implementation("io.dropwizard:dropwizard-jdbi3:$dropwizardVersion")
    implementation("io.dropwizard:dropwizard-client:$dropwizardVersion")
    implementation("io.dropwizard:dropwizard-forms:$dropwizardVersion")
    implementation("io.dropwizard:dropwizard-json-logging:$dropwizardVersion")
    implementation("io.dropwizard:dropwizard-assets:$dropwizardVersion")

    // Swagger
    implementation("io.swagger.core.v3:swagger-core-jakarta:$swaggerCoreVersion")
    implementation("io.swagger.core.v3:swagger-annotations-jakarta:$swaggerCoreVersion")
    implementation("io.swagger.core.v3:swagger-jaxrs2-jakarta:$swaggerCoreVersion")

    // when updating this make sure to update the reference in `Application.kt`
    // check for swagger changes after updating
    implementation("org.webjars:swagger-ui:5.17.14")

    // JDBI
    implementation("org.postgresql:postgresql:42.2.11")
    implementation("org.jdbi:jdbi3-kotlin:3.28.0")
    implementation("org.jdbi:jdbi3-kotlin-sqlobject:3.28.0")

    // Testing
    implementation("org.reflections:reflections:0.10.2")
    implementation("io.dropwizard:dropwizard-testing:$dropwizardVersion")

    implementation("org.junit.jupiter:junit-jupiter-api:$junitVersion")
    implementation("org.junit.jupiter:junit-jupiter-engine:$junitVersion")

    implementation("org.flywaydb:flyway-core:9.22.1")

    implementation("org.mockito:mockito-core:$mockitoVersion")
    implementation("org.mockito:mockito-inline:$mockitoVersion")
    implementation("org.mockito.kotlin:mockito-kotlin:5.1.0")


    implementation("io.kotest:kotest-runner-junit5-jvm:$kotestVersion")
    implementation("io.kotest:kotest-assertions-core-jvm:$kotestVersion")
    implementation("io.kotest:kotest-assertions-json:$kotestVersion")
}

configurations.implementation {
    // explicitly exclude transitive dependency swagger-annotations so we don't accidentally use them in our code
    // io.swagger:swagger-annotations uses OpenAPI 2.0
    // We use io.swagger.core.v3:swagger-annotations (OpenAPI 3.0) instead
    exclude(group = "io.swagger", module = "swagger-annotations")
}

tasks.resolve {
    outputFileName = "swagger"
    outputFormat = ResolveTask.Format.JSON
    prettyPrint = true
    sortOutput = true
    classpath = sourceSets.main.get().runtimeClasspath
    resourcePackages = setOf("app.api")
    outputDir = file("${project.rootDir}/src/main/resources/swagger")
    openApiFile = file("${project.rootDir}/src/main/resources/swagger/openapi-configuration.yaml")
}

tasks.register<Copy>("copySwaggerResources") {
    dependsOn(tasks.resolve)
    description  = "Copying ${tasks.resolve.get().outputDir}/swagger.json to $buildDir/resources/main/swagger'"
    from(tasks.resolve.get().outputDir).into("$buildDir/resources/main/swagger")
}

tasks.assemble {
    dependsOn("copySwaggerResources")
}

application {
    mainClass = "app.MainKt"
}

tasks.named("run", JavaExec::class.java) {
    args("server", "${project.rootDir}/config/config.yml")
}
