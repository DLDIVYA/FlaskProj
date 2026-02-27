Implementation of API Endpoints using Flask

Here we try to implement a basic user management system with the help of Api Endpoints

GET - To retrieve the data
POST - Create new resources
PUT - Replace a full resource
PATCH - Apply partial modifications
DELETE - Remove a resource

Installation:

- Ensure you have a code editor
- Install python latest stable version
- Install postman to test the api endpoints


- Create a virtual environment: python3 -m venv vent
- Activate the venv: Source venv/bin/activate

- pip install flask
- pip install flask-sqlalchemy

To run use:
- python3 app.py

Now we can test various endpoints using postman
GET: http://127.0.0.1:5000/api/users
GET a specific page: http://127.0.0.1:5000/api/users?page=<value>
GET a specific user: http://127.0.0.1:5000/api/users/<id>
POST: http://127.0.0.1:5000/api/users then pass json format data to insert a new record into the database
Use PUT or PATCH to partially update the existing data
DELETE: http://127.0.0.1:5000/api/users/<id>

sample data:{
            "age": 24,
            "city": "Din",
            "companyname": "xyz",
            "email": "abc5@gmail.com",
            "firstname": "aaa",
            "id": 567,
            "lastname": "bbb",
            "state": "TN",
            "web": "https://abc5.com",
            "zip": "123455"
        }
