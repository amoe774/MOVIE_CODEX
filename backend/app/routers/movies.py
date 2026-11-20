
#implementing crud operations in movies
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Movie
from app.schemas.movie import MovieCreate,MovieUpdate,MovieResponse

#admin privilages
from app.dependencies.dependency import require_admin

#creating an app router
router = APIRouter(
    prefix="/movies",
    tags=["movies"],
    #dependencies= [Depends(require_admin)]
    )

#creating a post endpoint to add movie to the db
@router.post("/create", response_model=MovieResponse)
async def create_movie(movie: MovieCreate, db: Session = Depends(get_db), current_user = Depends(require_admin)):
    new_movie = Movie(
        title = movie.title,
        description = movie.description,
        release_year= movie.release_year,
        image = movie.image,
        is_downloadable = movie.is_downloadable
    )
    #adding movie to the database
    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return new_movie

#viewing  all movies in the database
@router.get("/search_all", response_model= list[MovieResponse])
async def get_all_movies(db: Session = Depends(get_db)):
    movies = db.query(Movie).all()

    return movies


#getting movie by id
@router.get("/search{movie_id}", response_model=MovieResponse)
async def get_movie(movie_id: int, db: Session=Depends(get_db)):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if movie is None:
        raise HTTPException(status_code=404, detail="movie not found")
    
    return movie

#updating movies
@router.patch("/update{movie_id}", response_model=MovieResponse)
async def update_movie(movie_id: int, updated: MovieUpdate, db: Session =Depends(get_db),current_user = Depends(require_admin)):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    #returning error if movie is none
    if movie is None:
        raise HTTPException(status_code=404, detail="movie not found")

    updated_data = updated.model_dump(exclude_unset=True)
    #setting attributes
    for key, value in updated_data.items():
        setattr(movie,key,value)
    db.commit()
    db.refresh(movie)
    return movie

#deleting movie from the database
@router.delete("/delete{movie_id}")
async def delete_movie(movie_id: int, db: Session =Depends(get_db), current_user = Depends(require_admin)):
    movie = db.query(Movie).filter(Movie.id == movie_id).first()

    if movie is None:
        raise HTTPException(status_code=404, detail="movie not found")
    
    db.delete(movie)
    db.commit()

    return{
        "message" : f"movie id: {movie_id}, title:{movie.title } => deleted successfully!!"

    }


