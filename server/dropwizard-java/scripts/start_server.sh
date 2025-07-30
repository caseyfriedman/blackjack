#!/bin/bash
set -e
mkdir -p /var/log/${HOSTNAME}
java $JAVA_OPTS -jar dropwizard-java-all.jar server local-template.yml;
