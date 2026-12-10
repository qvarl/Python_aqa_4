from dataclasses import dataclass
from enum import Enum

from anyio import Path
from datetime import date

RESOURCES_DIR = Path(__file__).parent.parent / "resources"

class Gender(str,Enum):
    MALE = "Male"
    FEMALE = "Female"
    OTHER = "Other"

class Subject(str,Enum):
    MATHS = "Maths"
    PHYSICS = "Physics"
    READING = "Reading"

class Hobby(str,Enum):
    SPORTS = "Sports"
    READING = "Reading"
    MUSIC = "Music"

class State(str,Enum):
    UTTAR_PRADESH= "Uttar Pradesh"
    NCR = "NCR"

class City(str,Enum):
    DELHI = "Delhi"
    AGRA = "Agra"

@dataclass(frozen=True)
class User:
    first_name: str
    last_name: str
    email: str
    gender: Gender
    mobile: str
    birth_date: date
    subjects: tuple[Subject, ...]
    hobbies: tuple[Hobby, ...]
    picture_path: Path
    current_address: str
    state: State
    city: City



student = User(
    first_name="Oleg",
    last_name="Last",
    email="ivan.petrov@example.com",
    gender=Gender.MALE,
    mobile="9991234567",
    birth_date=date(1995, 5, 15),
    subjects=(Subject.MATHS, Subject.PHYSICS),
    hobbies=(Hobby.SPORTS, Hobby.READING),
    picture_path=RESOURCES_DIR / "avatar.png",
    current_address="123 Main Street, Apt 4B",
    state=State.UTTAR_PRADESH,
    city=City.AGRA,
)