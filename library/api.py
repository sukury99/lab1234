from ninja import NinjaAPI

api = NinjaAPI()

from films.api import router as films_router
from myapp.api import router as books_router

api.add_router("/films/", films_router)
api.add_router("/books/", books_router)