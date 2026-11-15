from sqlalchemy.orm import Session

from app.backend.database import engine
from app.backend.models import Formula1Drivers, Base

Driver_Data = [
    {"name": "Lewis Hamilton",
    "age": 40,
    "team": "Ferrari",
    "country": "United Kingdom", 
    "image_url": "https://video.formula1.com/assets/studio-templates/408c4b32-827a-bb82-4888-3a19e0a884ed/672e6ea6-f39f-4f26-8b15-8f2598aa842f/3e82a06f-65be-b6da-ec3b-3a19e142709d/thumbnail_medium.jpeg"
    },
    {"name": "Max Verstappen",
    "age": 28,
    "team": "Red Bull Racing", 
    "country": "Netherlands", 
    "image_url": "https://video.formula1.com/assets/studio-templates/0abbb046-2107-e9a9-3802-3a19eb0f3ef9/97db3409-d8b5-3b19-7211-3a19eb0f3efb/52a1e721-4708-4f10-f5f3-3a19eb1d10b1/thumbnail_medium.jpeg"
    },
    {"name": "Charles Leclerc",
    "age": 28,
    "team": "Ferrari", 
    "country": "Monaco", 
    "image_url": "https://video.formula1.com/assets/studio-templates/ac10a4fe-0bf1-aea9-6207-3a19e0b71aae/8f764b93-d17b-4b41-ac8a-911ad14ae60b/85e8ea2d-f363-f49c-679d-3a19e13bec06/thumbnail_medium.jpeg"
    },
    {"name": "Lando Norris",
    "age": 26,
    "team": "McLaren", 
    "country": "United Kingdom", 
    "image_url": "https://video.formula1.com/assets/studio-templates/8a8fbaf4-6cb2-f291-7491-3a19e12044b4/0a6b0aad-1462-4a52-b3c7-05653b0fd969/77670243-13bd-1df9-1100-3a19e138a621/thumbnail_medium.jpeg"
    },
    {"name": "Carlos Sainz",
    "age": 31,
    "team": "Williams", 
    "country": "Spain", 
    "image_url": "https://video.formula1.com/assets/studio-templates/e15a2eb1-1322-c771-b8d0-3a19dc1d8c67/cada8645-44c6-415d-a682-ecb43c56cbad/279c57a7-79e7-b0bb-113c-3a19e14dd804/thumbnail_medium.jpeg"
    },
    {"name": "Kimi Antonelli",
    "age": 19,
    "team": "Mercedes", 
    "country": "Italy", 
    "image_url": "https://video.formula1.com/assets/studio-templates/79e54102-83ed-2751-72ea-3a19eb5ef1ff/af5dbf9f-18b6-4864-c2b8-3a19eb5ef201/c98e4259-1363-5a39-b677-3a19eb6583e0/thumbnail_medium.jpeg"
    },
    {"name": "George Russell",
    "age": 28,
    "team": "Mercedes", 
    "country": "United Kingdom", 
    "image_url": "https://video.formula1.com/assets/studio-templates/e5c4249b-c664-062a-fe92-3a19eb24e921/3a203bb0-7581-72d3-f6e6-3a19eb24e921/e112d02c-3389-9dfc-ebc6-3a19eb5d3d1f/thumbnail_medium.jpeg"
    },
    {"name": "Oscar Piastri",
    "age": 24,
    "team": "McLaren", 
    "country": "Australia", 
    "image_url": "https://video.formula1.com/assets/studio-templates/d34c2821-e08c-32e3-b930-3a19e10f8f76/dc8a091f-c3b8-43d0-a78b-daa787360a8f/2cade7c1-32ff-e5a1-f210-3a19e13a1f43/thumbnail_medium.jpeg"
    },
    {"name": "Sergio Perez",
    "age": 35,
    "team": "Cadillac",
    "country": "Mexico", 
    "image_url": "https://video.formula1.com/assets/studio-templates/ae10a6ca-499a-0255-df07-3a1e3daa1f51/1d1a89a0-15c5-e9c1-6f30-3a1e3daa1f51/f2eb8eb6-0bc8-1bc5-612f-3a1eb5374bfe/thumbnail_medium.jpeg"
    },
    {"name": "Nico Hulkenberg",
    "age": 38,
    "team": "Audi", 
    "country": "Germany",
    "image_url": "https://video.formula1.com/assets/studio-templates/709f5eae-012b-211c-b4d1-3a19dc0234d6/178a4271-fd61-4ae7-8f4f-ba0ec7106f71/298c4cd9-334a-291a-e5b4-3a19e14a60f5/thumbnail_medium.jpeg"
    },
    {"name": "Gabriel Bortoleto",
    "age": 21,
    "team": "Audi", 
    "country": "Brazil", 
    "image_url": "https://video.formula1.com/assets/studio-templates/28c43e9c-26da-77a6-d01a-3a19dbe87bc5/d78e70dd-a2f3-4282-97c6-90218b560d1e/fc5a4703-0966-0f18-3480-3a19e14caf91/thumbnail_medium.jpeg"
    },
    {"name": "Fernando Alonso",
    "age": 44,
    "team": "Aston Martin", 
    "country": "Spain", 
    "image_url": "https://video.formula1.com/assets/studio-templates/815cfbb3-0d5f-0abd-ee0b-3a19eb65a523/05452547-a815-f0fd-0416-3a19eb65a523/5cdbc361-c15a-71bc-de24-3a19eb76dbe6/thumbnail_medium.jpeg"
    }
]

def populate():
    Base.metadata.create_all(bind=engine)
    with Session(bind=engine) as session:
        if session.query(Formula1Drivers).count() > 0:
            return
        for drivers in Driver_Data:
            session.add(Formula1Drivers(**drivers))
        session.commit()

def reset():
    Base.metadata.create_all(bind=engine)
    with Session(bind=engine) as session:
        session.query(Formula1Drivers).delete()
        session.commit()
    populate()


if __name__ == "__main__":
    reset()