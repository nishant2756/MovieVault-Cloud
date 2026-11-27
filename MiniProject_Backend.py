import firebase_admin
from firebase_admin import credentials, firestore

# Firebase connection setup
cred = credentials.Certificate("creditors.json")
if not firebase_admin._apps:
    firebase_admin.initialize_app(cred)

db = firestore.client()
movies_ref = db.collection("movies")


def MovieData():
    # Firestore automatically manages collections when documents are added
    pass


def AddMovieRec(Movie_ID, Movie_Name, Release_Date, Director, Cast, Budget, Duration, Rating):
    data = {
        "Movie_ID": Movie_ID,
        "Movie_Name": Movie_Name,
        "Release_Date": Release_Date,
        "Director": Director,
        "Cast": Cast,
        "Budget": Budget,
        "Duration": Duration,
        "Rating": Rating,
    }
    movies_ref.add(data)


def ViewMovieData():
    docs = movies_ref.stream()
    rows = []
    for doc in docs:
        movie = doc.to_dict()
        # Maintaining exact column order expected by the frontend
        rows.append([
            movie.get("Movie_ID", ""),
            movie.get("Movie_Name", ""),
            movie.get("Release_Date", ""),
            movie.get("Director", ""),
            movie.get("Cast", ""),
            movie.get("Budget", ""),
            movie.get("Duration", ""),
            movie.get("Rating", ""),
        ])
    return rows


def DeleteMovieRec(id):
    docs = movies_ref.where("Movie_ID", "==", id).stream()
    for doc in docs:
        doc.reference.delete()


def SearchMovieData(Movie_ID="", Movie_Name="", Release_Date="", Director="", Cast="", Budget="", Duration="", Rating=""):
    query_ref = movies_ref

    if Movie_ID:
        query_ref = query_ref.where("Movie_ID", "==", Movie_ID)
    elif Movie_Name:
        query_ref = query_ref.where("Movie_Name", "==", Movie_Name)
    elif Release_Date:
        query_ref = query_ref.where("Release_Date", "==", Release_Date)
    elif Director:
        query_ref = query_ref.where("Director", "==", Director)
    elif Cast:
        query_ref = query_ref.where("Cast", "==", Cast)
    elif Budget:
        query_ref = query_ref.where("Budget", "==", Budget)
    elif Duration:
        query_ref = query_ref.where("Duration", "==", Duration)
    elif Rating:
        query_ref = query_ref.where("Rating", "==", Rating)

    docs = query_ref.stream()
    rows = []
    for doc in docs:
        movie = doc.to_dict()
        rows.append([
            movie.get("Movie_ID", ""),
            movie.get("Movie_Name", ""),
            movie.get("Release_Date", ""),
            movie.get("Director", ""),
            movie.get("Cast", ""),
            movie.get("Budget", ""),
            movie.get("Duration", ""),
            movie.get("Rating", ""),
        ])
    return rows


def UpdateMovieData(id, Movie_ID="", Movie_Name="", Release_Date="", Director="", Cast="", Budget="", Duration="", Rating=""):
    docs = movies_ref.where("Movie_ID", "==", id).stream()
    for doc in docs:
        doc.reference.update({
            "Movie_ID": Movie_ID,
            "Movie_Name": Movie_Name,
            "Release_Date": Release_Date,
            "Director": Director,
            "Cast": Cast,
            "Budget": Budget,
            "Duration": Duration,
            "Rating": Rating,
        })