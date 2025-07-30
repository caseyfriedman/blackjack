package com.hackathon.sample;

import com.google.inject.Inject;
import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.media.Content;
import io.swagger.v3.oas.annotations.media.Schema;
import io.swagger.v3.oas.annotations.responses.ApiResponse;
import io.swagger.v3.oas.annotations.tags.Tag;

import lombok.AllArgsConstructor;
import lombok.extern.slf4j.Slf4j;

import jakarta.inject.Singleton;
import jakarta.ws.rs.GET;
import jakarta.ws.rs.POST;
import jakarta.ws.rs.Path;
import jakarta.ws.rs.Produces;
import jakarta.ws.rs.core.MediaType;
import jakarta.ws.rs.core.Response;
import java.util.List;

@Slf4j
@Path("sample")
@Tag(name = "Sample API")
@Produces(MediaType.APPLICATION_JSON)
@AllArgsConstructor(onConstructor = @__({@Inject}))
@Singleton
public class SampleResource {

    SampleRepository sampleRepository;
    SampleService sampleService;

    @GET
    @Path("hello")
    @Operation(summary = "return hello")
    @ApiResponse(responseCode = "200", content = @Content(schema = @Schema(implementation = SampleResponse.class)))
    public Response getHello() {
        log.info("Hello there");
        SampleResponse response = SampleResponse.builder()
                .output("hello")
                .build();
        return Response.ok(response).build();
    }

    @GET
    @Path("sample_data")
    @Operation(summary = "sample_data")
    @ApiResponse(responseCode = "200", content = @Content(schema = @Schema(implementation = SampleResponse.class)))
    public Response getSampleData() {
        log.info("Retrieving entries from DB");
        List<String> allData = sampleRepository.getSomeData();
        log.info("Found {}", allData);
        SampleResponse response = SampleResponse.builder()
                .entries(allData)
                .build();
        return Response.ok(response).build();
    }

    @POST
    @Path("echo")
    @Operation(summary = "return the input in uppercase")
    @ApiResponse(responseCode = "200", content = @Content(schema = @Schema(implementation = SampleResponse.class)))
    public Response echo(@Parameter final SampleRequest request) {
        log.info("Received {}", request.getInput());
        String output = sampleService.toUpperCase(request.getInput());
        SampleResponse response = SampleResponse.builder()
                .output(output)
                .build();
        return Response.ok(response).build();
    }
}
