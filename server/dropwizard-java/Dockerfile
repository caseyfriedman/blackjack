FROM openjdk:17-jdk-slim as app

# Copy files over
ADD build/libs/dropwizard-java-all.jar /opt/dropwizard-java-all.jar
ADD config/local-template-docker.yml /opt/local-template.yml
ADD scripts /app/src/scripts
WORKDIR /opt

EXPOSE 8080
ENTRYPOINT ["/app/src/scripts/entrypoint.sh"]
CMD ["/app/src/scripts/start_server.sh"]
