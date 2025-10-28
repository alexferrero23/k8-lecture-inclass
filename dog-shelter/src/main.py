from fastapi import FastAPI 

from src.models import Dog

app = FastAPI()

dogs = []

@app.post("/dogs")
def create_dog(dog: Dog):
    """
    Method to create a new dog

    Args:
        dog [Dog]: Dog object from models.py to be created

    Returns:
        Dog: Created Dog object
    """
    dogs.append(dog)
    return dog


@app.get("/dogs")
def get_dogs():
    """
    Get all the dogs in the pseudo database

    Returns:
        dogs [list]: All dogs in the pseudo database

    """
    return dogs
