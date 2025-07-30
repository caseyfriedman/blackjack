package app.api

import com.google.inject.Inject
import com.google.inject.Singleton
import jakarta.ws.rs.Consumes
import jakarta.ws.rs.GET
import jakarta.ws.rs.Path
import jakarta.ws.rs.PathParam
import jakarta.ws.rs.Produces
import jakarta.ws.rs.core.MediaType
import jakarta.ws.rs.core.Response

@Path("")
@Singleton
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
class AppResource @Inject constructor() {

    @GET
    @Path("test/{input}")
    fun v1CreateAccount(
        @PathParam("input") input: String,
    ): Response {
        println("Here $input")
        return Response.ok().build()
    }
}
