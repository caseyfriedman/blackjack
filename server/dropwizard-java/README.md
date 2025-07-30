# dropwizard-java

### Backend Setup ###

##### Java 17 JDK #####
Mac:

`brew update`

`brew tap adoptopenjdk/openjdk`

`brew install openjdk@17 `

Set JAVA_HOME, i.e.
`sudo ln -sfn /usr/local/opt/openjdk@17/libexec/openjdk.jdk /Library/Java/JavaVirtualMachines/openjdk-17.jdk`
`export JAVA_HOME="$(/usr/libexec/java_home -v 17)"`

##### Docker #####
https://docs.docker.com/docker-for-mac/install/#download-docker-for-mac

##### IntelliJ #####
https://www.jetbrains.com/idea/download/#section=mac Either download the free Community Edition or use the 30-day trial for the Ultimate Edition

IMPORTANT: Make sure to use a current version of IntelliJ.

##### Backend Setup Steps #####
IntelliJ
Launch IntelliJ
Import Project
Select the build.gradle file from the repository

To build your code:
`./gradlew build`

To run the DB:
`docker compose up --build --detach hackathon_db`

To run the server:
Either directly from the jar:

`java -jar ./build/libs/dropwizard-java-all.jar server ./config/local-template.yml`

Or from docker:
`./gradlew clean build && docker-compose up --build dropwizard-java-app && docker-compose down`

Useful Links and Commands
Swagger: http://localhost:8080/swagger#/Sample_API

GET: curl http://localhost:8080/sample/hello

POST: curl --header "Content-Type:application/json" --request POST --data '{"input": "hello world"}' http://localhost:8080/sample/echo
POST: curl --header "Content-Type:application/json" --request POST http://localhost:8080/sample/game

Connect to the DB: psql -h localhost -p 5432 -U postgres -d db

CREATE TABLE if NOT EXISTS SAMPLE (id serial NOT NULL PRIMARY key, some_data text);

INSERT INTO SAMPLE (some_data) VALUES ('yellow');

GET: curl http://localhost:8080/sample/sample_data
