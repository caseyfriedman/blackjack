CREATE TABLE if NOT EXISTS SAMPLE (
                                      id serial NOT NULL PRIMARY key,
                                      some_data text
);

INSERT INTO SAMPLE (some_data) VALUES ('yellow');
