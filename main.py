#problem statement:
#create a fastapi on the topic of student feedback form and perform all the httpmethods (get ,post,put,delete)
#soft delete ,hard delete)create a schema and tables in it 
#creating all the httpmethods for students,teachers and feedbacks table 
#connect the database to fast api connection to database updates the databse when performing any action in the docs url

#----------code------

#import all neccesary libraries 
# from fast api library import fastapi and httexception to raise exception in the httmp methods
#from typing library import optional (which we can give values or keep it as empty)
#from pydantc import basemodel (pydantic models are used for validating the data )
#from sqlalchemy(coverts sqlqueries to python models) import crete_engine(connects databse)and import datatypes 
#orm means object relation mapping is used for interacting with the database insead of writing sql querties we can write python classes
#sessionmaker :in which we can crete,update sessions indb 
#declarative_base it is a base model for all th etables
#relationship links to the other table
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy import create_engine, Column, Integer, String, Text, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base, relationship, Session

#database connection 
#path of the db tells how to connect db with username,password
DATABASE_URL = "postgresql://postgres:1234@localhost:5432/student_feedback_db"
#connects databse to the engine
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
#autoflush=false ,it doesnot saves the changes permantly
#autocommit=false ,it doesnot svaes the changes in db until we call the function 
Base = declarative_base()
#all the models and classes are inherited from this base class

#orm models
#student table
class Student(Base):
    __tablename__ = "students"               #tablename
    __table_args__ = {"schema": "feedback"}   #schema name

    id = Column(Integer, primary_key=True)     #primary_key :unique values+not null
    name = Column(String(100))
    email = Column(String(120), unique=True)
    course = Column(String(120))
    is_deleted = Column(Boolean, default=False)   #softdelete parameter

    feedbacks = relationship("Feedback", back_populates="student")  #back_populates have the relation with both ends like in feedbacl table has stduent details in it

#teacher table
class Teacher(Base):
    __tablename__ = "teachers"            #tablename
    __table_args__ = {"schema": "feedback"}    #schema name

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    subject = Column(String(120))
    email = Column(String(120), unique=True)
    is_deleted = Column(Boolean, default=False)

    feedbacks = relationship("Feedback", back_populates="teacher")  #connects the table in 2 ways

#feedback table
class Feedback(Base):
    __tablename__ = "feedbacks"
    __table_args__ = {"schema": "feedback"}

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("feedback.students.id"))
    teacher_id = Column(Integer, ForeignKey("feedback.teachers.id"))
    rating = Column(Integer)
    comments = Column(Text)
    is_deleted = Column(Boolean, default=False)

    student = relationship("Student", back_populates="feedbacks")
    teacher = relationship("Teacher", back_populates="feedbacks")

# creating a base class for all the tables
Base.metadata.create_all(bind=engine)

#creating pydantic models ,we can create any no of pydantic models which validates the data
#for students
class StudentSchema(BaseModel):
    name: str
    email: str
    course: str

class StudentUpdate(BaseModel):         #used students in patch http method
    name: Optional[str]
    email: Optional[str]
    course: Optional[str]

#fro teachers
class TeacherSchema(BaseModel):
    name: str
    subject: str
    email: str


class TeacherUpdate(BaseModel):         #used in  teachers patch http method
    name: Optional[str]
    subject: Optional[str]
    email: Optional[str]

# for feedbacks
class FeedbackSchema(BaseModel):
    student_id: int
    teacher_id: int
    rating: int
    comments: Optional[str]

class FeedbackUpdate(BaseModel):                #used in  feedback patch hthp method
    rating: Optional[int]
    comments: Optional[str]

#dependency injection :starts the session makes the action and closes the db
def get_db():
    db = SessionLocal()
    try:
        yield db    #provide a resource and cleanup the code after we run 
    finally:
        db.close()

#this the main api without this fast api will not work
app = FastAPI(title="Student-Teacher Feedback API")   #titile for api

#creating students 
@app.post("/students")
def create_student(data: StudentSchema, db: Session = Depends(get_db)): #data is a parameter and get_db from dependency injection
    student = Student(**data.dict())
    db.add(student)    #adds the fields
    db.commit()        #save the changes
    db.refresh(student)  #reloads the data
    return student

#get students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):  #starts the session
    return db.query(Student).filter(Student.is_deleted == False).all()  #return all the values

#update the data by id
@app.put("/students/{id}")
def update_student(id: int, data: StudentSchema, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id, Student.is_deleted == False).first()
    if not student:
        raise HTTPException(404, "Student not found")

    for k, v in data.dict().items():  #loop the data and gives in the form of key value pairs
        setattr(student, k, v)        #assigning the values to student
                                        #setattributes set the object value dynamically
    db.commit()                        #saves the changes
    return student                     #return data

#updates only few values using patch by id
@app.patch("/students/{id}")
def patch_student(id: int, data: StudentUpdate, db: Session = Depends(get_db)):  #start the session
    student = db.query(Student).filter(Student.id == id, Student.is_deleted == False).first()  #first matches the first row in the table
    if not student:
        raise HTTPException(404, "Student not found")

    for k, v in data.dict(exclude_unset=True).items():  #eclude_unset is used in patch function which uodates only the fields updated by the users others it will ignore the which are not givenby user
        setattr(student, k, v)     #assign the values

    db.commit()                    #save the changes
    return student

#soft delete by id
@app.delete("/students/{id}/soft")
def soft_delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(404, "Student not found")

    student.is_deleted = True   #delete the data temporarily when its true
    db.commit()                  #saves the cahnges in the db
    return {"message": "Soft deleted"}

#hard delete by id
@app.delete("/students/{id}/hard")
def hard_delete_student(id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == id).first()
    if not student:
        raise HTTPException(404, "Student not found")

    db.delete(student)    #delete the rows permantly in the db
    db.commit()
    return {"message": "Hard deleted"}

#teacher http methods
@app.post("/teachers")
def create_teacher(data: TeacherSchema, db: Session = Depends(get_db)):
    teacher = Teacher(**data.dict())
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher
#get all the teachers data
@app.get("/teachers")
def get_teachers(db: Session = Depends(get_db)):
    return db.query(Teacher).filter(Teacher.is_deleted == False).all()

#update all the teacher fields
@app.put("/teachers/{id}")
def update_teacher(id: int, data: TeacherSchema, db: Session = Depends(get_db)):
    teacher = db.query(Teacher).filter(Teacher.id == id, Teacher.is_deleted == False).first()
    if not teacher:
        raise HTTPException(404, "Teacher not found")

    for k, v in data.dict().items():
        setattr(teacher, k, v)

    db.commit()
    return teacher

#update only few values in teacher field
@app.patch("/teachers/{id}")
def patch_teacher(id: int, data: TeacherUpdate, db: Session = Depends(get_db)):
    teacher = db.query(Teacher).filter(Teacher.id == id, Teacher.is_deleted == False).first()
    if not teacher:
        raise HTTPException(404, "Teacher not found")

    for k, v in data.dict(exclude_unset=True).items():
        setattr(teacher, k, v)

    db.commit()
    return teacher

#perform softdelete by id
@app.delete("/teachers/{id}/soft")
def soft_delete_teacher(id: int, db: Session = Depends(get_db)):
    teacher = db.query(Teacher).filter(Teacher.id == id).first()
    if not teacher:
        raise HTTPException(404, "Teacher not found")

    teacher.is_deleted = True
    db.commit()
    return {"message": "Soft deleted"}

#perform harddelete by id
@app.delete("/teachers/{id}/hard")
def hard_delete_teacher(id: int, db: Session = Depends(get_db)):
    teacher = db.query(Teacher).filter(Teacher.id == id).first()
    if not teacher:
        raise HTTPException(404, "Teacher not found")

    db.delete(teacher)
    db.commit()
    return {"message": "Hard deleted"}

#CREATING FEEDBACK 
@app.post("/feedbacks")
def add_feedback(data: FeedbackSchema, db: Session = Depends(get_db)):
    feedback = Feedback(**data.dict())
    db.add(feedback)
    db.commit()
    db.refresh(feedback)
    return feedback

#get all the values from feedback table
@app.get("/feedbacks")
def get_feedbacks(db: Session = Depends(get_db)):
    return db.query(Feedback).filter(Feedback.is_deleted == False).all()

#update all the fields in he feedback table
@app.put("/feedbacks/{id}")
def update_feedback(id: int, data: FeedbackSchema, db: Session = Depends(get_db)):
    feedback = db.query(Feedback).filter(Feedback.id == id, Feedback.is_deleted == False).first()
    if not feedback:
        raise HTTPException(404, "Feedback not found")

    for k, v in data.dict().items():
        setattr(feedback, k, v)

    db.commit()
    return feedback
#update only few values in the feedbacks tbale
@app.patch("/feedbacks/{id}")
def patch_feedback(id: int, data: FeedbackUpdate, db: Session = Depends(get_db)):
    feedback = db.query(Feedback).filter(Feedback.id == id, Feedback.is_deleted == False).first()
    if not feedback:
        raise HTTPException(404, "Feedback not found")

    for k, v in data.dict(exclude_unset=True).items():    #used for patch method to update only the values which uses by user
        setattr(feedback, k, v)

    db.commit()
    return feedback

#performs soft delete operation by id
@app.delete("/feedbacks/{id}/soft")
def soft_delete_feedback(id: int, db: Session = Depends(get_db)):
    feedback = db.query(Feedback).filter(Feedback.id == id).first()
    if not feedback:
        raise HTTPException(404, "Feedback not found")

    feedback.is_deleted = True            #perfoms soft deelete
    db.commit()
    return {"message": "Soft deleted"}

#performs hard delete by id
@app.delete("/feedbacks/{id}/hard")
def hard_delete_feedback(id: int, db: Session = Depends(get_db)): #start the session
    feedback = db.query(Feedback).filter(Feedback.id == id).first()
    if not feedback:
        raise HTTPException(404, "Feedback not found")

    db.delete(feedback)                        #deletes the data permantly
    db.commit()                                #saves the changes
    return {"message": "Hard deleted"}
