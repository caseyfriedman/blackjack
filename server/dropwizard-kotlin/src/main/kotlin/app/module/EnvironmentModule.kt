package app.module

import com.google.gson.Gson
import com.google.gson.GsonBuilder
import com.google.gson.JsonDeserializer
import com.google.gson.JsonPrimitive
import com.google.gson.JsonSerializer
import com.google.inject.AbstractModule
import java.time.LocalDate
import java.time.OffsetDateTime
import java.time.format.DateTimeFormatter
import java.util.Base64

class EnvironmentModule : AbstractModule() {
    override fun configure() {
        binder().run {
            val gson = GsonBuilder()
                .registerTypeAdapter(
                    LocalDate::class.java,
                    JsonSerializer<LocalDate> { localDate, _, _ ->
                        JsonPrimitive(DateTimeFormatter.ISO_LOCAL_DATE.format(localDate))
                    },
                )
                .registerTypeAdapter(
                    LocalDate::class.java,
                    JsonDeserializer<LocalDate> { json, _, _ ->
                        LocalDate.parse(json.asString, DateTimeFormatter.ISO_LOCAL_DATE)
                    },
                )
                .registerTypeAdapter(
                    OffsetDateTime::class.java,
                    JsonDeserializer<OffsetDateTime> { json, _, _ ->
                        OffsetDateTime.parse(json.asString, DateTimeFormatter.ISO_OFFSET_DATE_TIME)
                    },
                )
                .setPrettyPrinting()
                .create()!!
            bind(Gson::class.java).toInstance(gson)

        }
    }
}
