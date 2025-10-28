# from fastapi import FastAPI, Depends
# from typing import List
# import json
# from sqlalchemy import text

# from src.models import Dog
# from src.ddbb import SessionLocal

# app = FastAPI()


# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.post("/dogs", response_model=Dog)
# def create_dog(dog: Dog, db=Depends(get_db)):
#     """
#     Create a new dog and inserts it in the DDBB

#     Args:
#         dog (Dog): Dog object to be created
#         db: DDBB session

#     Returns:
#         Dog: Created dog object
#     """

#     weight_json = json.dumps(dog.weight.model_dump(), default=str)
#     feeding_json = json.dumps(dog.feeding.model_dump(), default=str)
#     activity_json = json.dumps(dog.activity.model_dump(), default=str)

#     db.execute(
#         text("""
#             INSERT INTO dogs
#             (id, name, sex, birthdate, condition, breed, color, weight, feeding, activity, is_vaccinated)
#             VALUES
#             (:id, :name, :sex, :birthdate, :condition, :breed, :color, :weight, :feeding, :activity, :is_vaccinated)
#         """),
#         {
#             "id": str(dog.id),
#             "name": dog.name,
#             "sex": dog.sex.value,
#             "birthdate": dog.birthdate,
#             "condition": dog.condition,
#             "breed": dog.breed,
#             "color": dog.color,
#             "weight": weight_json,
#             "feeding": feeding_json,
#             "activity": activity_json,
#             "is_vaccinated": dog.is_vaccinated
#         }
#     )
#     db.commit()
#     return dog


# @app.get("/dogs", response_model=List[Dog])
# def get_dogs(db=Depends(get_db)):
#     """
#     Gets all dogs in the DDBB

#     Args:
#         db: DDBB session

#     Returns:
#         Dog: Created dog object
#     """
#     result = db.execute(text("SELECT * FROM dogs")).mappings().all()
#     dogs = []
#     for row in result:
#         print(row)
#         dog = Dog(
#             id=row["id"],
#             name=row["name"],
#             sex=row["sex"],
#             birthdate=row["birthdate"],
#             condition=row["condition"],
#             breed=row["breed"],
#             color=row["color"],
#             weight=row["weight"],
#             feeding=row["feeding"],
#             activity=row["activity"],
#             is_vaccinated=row["is_vaccinated"]
#         )
#         dogs.append(dog)
#     return dogs