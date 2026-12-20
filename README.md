#  RETRIEVAL AND INSERTION TO STUDENTS' DATABASE VIA FLASK API AND POSTGRESQL
This project helps with insertion and retrieval of relations from the Student_Info database which holds necessary information about the students including Student ID, Name, Age, Department and GPA. The API server is made with flask API and runs on port 5000, whereas database server created with postgres runs on port 5432, both running on local host i.e *127.0.0.1*. 
#### Objectives:
It is merely an assignment with least incentive of application. It is thus designed only for us to know useful concepts arising in the area of Backend Software Engineering such as Database Design, HTTP commands such as GET, POST etc, SQL language, APIs(Flask API). 

### Description Of Selected Application
We have choosen Academic Database due to the virtue of simplicity it provides. 

### Database Design and Structure
Database was designed with PostgreSQL with only one relation "Students". The database was named Student_Info. It had columns labeled "Student ID", "Name", "Age", "Department", "GPA", where the names have their respective meanings. There is nothing too ambigous.
PostgreSQL uses client-server architecture. In this case, server is the local host and client is the API.

### Introduction to APIs and Their Role
APIs act like a glue between a client and the database. The Client sends requests such as GET or POST through the API and communicates with the database server. In broad terms API(Application Programming Interface) defines how one application communicates with the other for eg: In case of linux kernel, user space interacts with kernel space via syscall APIs.
The medium of communication here are .json(javascript object notation) files.

## Description of the implemented API endpoints

## Explanation of GET and POST requests.
GET and POST are HTTP requests. GET asks to retrieve data from a given URL whereas POST forwards data to the URL, and the server decides what to do with it. In either of the requests, the server may throw 404(Client side error), 200(Success), 403(Permission forbidden), 500(Server Side Error).
## Explanation of API–database Communication
Whenever API server is running and client requests it to do something via requests module in python, it communicates through the endpoints using GET or POST requests to the database server. 
Alternatively we can also do `curl *url/relation* ` in the terminal as it requests GET to the API server.
## Explanation of JSON-to-Pandas Conversion
JSON to pandas conversion was done with the help of DataFrame() method in pandas module, which converts json file to a readable table format.
## Results and Screenshots of the Implementation.

## Conclusion and Possible Improvements
Currently it posseses the ability to only retrieve and add information to the database. It shall be improved later on to implement additional requests such as PUT and DELETE via the API
