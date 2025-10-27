Project Overview

This project is a simple web app made for uploading files and keeping track of them.
It has two main pages — one for uploading a file and another for showing all the uploaded files in a table.

The backend is built with FastAPI and SQLAlchemy, and the frontend is done using normal HTML, CSS and JavaScript.
It saves the uploaded file locally and stores the file details like original name, size and uploaded time in a SQLite database.

How I Set It Up

First, I created a new folder named OptiExtract_Project and opened it in VS Code.
Then I made a virtual environment using:

```
python -m venv venv
```

and activated it with:

```
venv\Scripts\activate
```

After that I installed all the required packages:

```
pip install fastapi uvicorn sqlalchemy python-multipart
```

Then I created the main files:
main.py, database.py, models.py, and also two HTML pages inside the templates folder.

To run the project I used this command:

```
uvicorn main:app --reload
```

Then I opened the browser at http://127.0.0.1:8000/docs to check if the APIs were working.

```
OptiExtract_Project/
│
├── main.py
├── database.py
├── models.py
├── templates/
│   ├── upload.html
│   └── history.html
├── static/
│   └── uploaded_files/
└── DOCUMENTATION.md
```

Why I Built It Like This

I used UUID for file names so that if someone uploads files with the same name, they don’t replace each other.
I used SQLite because it’s simple and I didn’t have to set up a separate server.

I first save the actual file on my computer, then immediately insert its information into the database.
This way both stay in sync.

I kept the HTML pages separate to make it easier to manage later.
Also added some simple CSS to make it look clean but not too fancy.

Problems I Faced

At first, when I tried to upload a file, I got an error saying
Form data requires "python-multipart" to be installed.
So I installed that library and it worked fine after that.

I also got a “Not Found” message when I opened 127.0.0.1:8000, but later I learned that FastAPI doesn’t serve HTML by default, so I created separate routes /upload and /history to display my pages.

One more issue was with CORS, but I fixed it by adding CORSMiddleware in my FastAPI app.

What I Learned

This small project helped me understand how frontend and backend connect together.
I learned:

- how to create and run FastAPI endpoints

- how to save and retrieve data using SQLAlchemy

- and how to use simple JavaScript fetch to call backend APIs.

It was my first time trying full stack in FastAPI, so it was a good learning experience overall.

```
fastapi
uvicorn
sqlalchemy
python-multipart
```