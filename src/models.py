from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, ForeignKey, Column, Table
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List


db = SQLAlchemy()

favorite_character = Table(
    "favorite_character",
    db.Model.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("character_id", ForeignKey("characters.id")),
)

favorite_akatsuki = Table(
    "favorite_akatsuki",
    db.Model.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("akatsuki_id", ForeignKey("akatsuki.id")),
)

favorite_tailed_beast = Table(
    "favorite_tailed_beast",
    db.Model.metadata,
    Column("user_id", ForeignKey("user.id")),
    Column("tailedbeast_id", ForeignKey("tailedbeast.id")),
)



class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    characters: Mapped [List["Character"]] = relationship(secondary=favorite_character)
    akatsuki: Mapped[List["Akatsuki"]] = relationship(secondary=favorite_akatsuki)
    tailed_beast: Mapped[List["TailedBeast"]] = relationship(secondary=favorite_tailed_beast)

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "name": self.name
            # do not serialize the password, its a security breach
        }

class Character(db.Model):
    __tablename__ = "characters"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    image: Mapped[str] = mapped_column(String(255), nullable=False)
    debut: Mapped[str] = mapped_column(String(50), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "image": self.image,
            "debut": self.debut
        }
    

class TailedBeast(db.Model):
    __tablename__ = "tailedbeast"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    image: Mapped[str] = mapped_column(String(255), nullable=False)
    jinchuriki: Mapped[str] = mapped_column(String(50), nullable=False)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "image": self.image,
            "jinchuriki": self.jinchuruki
        }
        

class Akatsuki(db.Model):
    __tablename__ = "akatsuki"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(20), nullable=False)
    image: Mapped[str] = mapped_column(String(255), nullable=False)
    clan: Mapped[str] = mapped_column(String(20), nullable=False)


    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "image": self.image,
            "clan": self.clan
        }