from datetime import date
from typing import List
from ninja import NinjaAPI, Schema
from django.shortcuts import get_object_or_404
from .models import *
from ninja import FilterSchema, FilterLookup
from typing import Annotated, Optional
from ninja import Query
from ninja import File, UploadedFile
from ninja.pagination import paginate, LimitOffsetPagination
from ninja import Router

router = Router(tags=["Films"])

class PersonOut(Schema):
    id: int
    first_name: str
    last_name: str

class FilmOut(Schema):
    id: int
    title: str
    description: str

class ReviewOut(Schema):
    id: int
    text: str
    rating: int
    author: PersonOut

class PersonIn(Schema):
    first_name: str
    last_name: str

@router.post("/persons")
def create_person(request, payload: PersonIn):
    person = Person.objects.create(**payload.dict())
    return {"id": person.id}


@router.get("/persons", response=List[PersonOut])
def list_persons(request):
    return Person.objects.all()