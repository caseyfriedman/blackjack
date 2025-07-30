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
`gradle run`
