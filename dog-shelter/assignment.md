<p>
  <img src="../imgs/dog-shelter.jpeg" width="300" /> 
</p>

Estás ayudando a un amigo tuyo que tiene un refugio de perros abandonados. 
Le gestión manual del refugio se le esta yendo de las manos y ha decidido pedirte ayuda para que le eches un cable a automatizar todo lo que puedas.

Te ha pedido:
  * Crea un contenedor de Docker con una imagen de Python, con las librerias FastAPI y Uvicorn instaladas, y una base de datos Postgres. Usa una user defined bridge network.
  * Crea una tabla en Postgres y utilizala de backend junto con la API para almacenar todo. Usa DBeaver porque es mas comodo que la terminal
  * Crea endpoints que las máquinas puedan llamar. Debes crear endpoints create, read, update y delete para crear nuevos registros de perros, leer información de perros que ya esten registrados, actualizar atributos de esos perros y borrarlos cuando los adopten, respectivamente.
  * Usa la librería Pydantic para validar que los modelos de entrada y salida son correctos.
Este es un ejemplo de la respuesta que tiene que devolver la API:
```
[
  {
    "name": "Toby",
    "sex": "Male",
    "birthdate": "2023-02-11T03:21:00.000000",
    "condition": "Healthy",
	"breed": "Labrator",
	"color": "Black",
    "weight": {
      "mass_kg": 25,
      "last_measured": "2024-11-02T11:15:00.000000"
    },
    "feeding": {
      "amount_kg": 0.5,
      "cron_schedule": "0 8,18 * * *", 
      "last_measured": "2024-11-03T11:00:00.000000"
    },
    "activity": {
      "last_walk": "2024-11-03T07:30:00.000000",
      "cron_schedule": "0 7,14,21 * * *",
      "duration_min": 30
    },
	"is_vaccinated": true
  }
]
```

Si tienes tiempo, le haces el favor bien:
  * Añade un método para filtrar los perros, por ejemplo, por raza o por sexo.
  * Puedes añadir unos tests para mejorar la calidad del software.
  * Puedes desplegarlo en la nube.
  * Puedes añadir una GitHub Action para el CI/CD.
  * Puedes crear un Front basico con Streamlit o Dash para evitar interactuar directamente con la API.

