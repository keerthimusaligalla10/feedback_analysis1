# from fastapi import FastAPI,HTTPException
# from typing import Optional
# from pydantic import BaseModel
# from sqlalchemy import create_engine,column,INTEGER,String,Text,Boolean,ForeignKey
# from sqlalchemy.orm import sessionmaker,declarative_base,Relationship

# DATABASE_URL=""
# engine=create_engine(DATABASE_URL)
# sessionLocal=sessionmaker(bind=engine)
# base=declarative_base()

# class student(base):
#     __table__="students"
#     id=column(INTEGER)
#     name=column(String)
#     email=column(String)
#     course=column(String)
#     is_active=column(Boolean)

#     feedbacks=Relationship("Feedback",back_populates="students")

# class Teacher(base):
#     __table__="teacher"
#     id=column(INTEGER)
#     name=column(String)
#     roll_no=column(INTEGER)
#     email=column(String)
#     course=column(String)
#     is_active=column(Boolean)

#     feedbacks=Relationship("Feedbacks",back_populates="Teachers")

# class Feedback(base):
#     __table__="feedbacks"
#     id=column(INTEGER)
#     student.id=column(INTEGER,Foreignkey(student.id))
#     Teacher.id=column(INTEGER,Foreignkey(teacher.id))
#     feedback=column(Text)
#     rating=column(String)
#     is_active=column(Boolean)

#     student=Relationship("Feedbacks",back_populates="feedbacks")
#     teachers=Relationship("Feedbacks",back_populates="feedbacks")

# base.metadata.cretae_engine(bind=engine)

# app=FastAPI(title="stduent feedback _form")

# class studentForm(BaseModel):
#     id:int
#     roll_no:int
#     name=str
#     email=str
#     course=str

# class studentpatch(BaseModel):
#     name:Optional[str]
#     email:Optional[str]
#     course:Optional[str]

# class teacherform(BaseModel):
#     name:str
#     subject:str
#     email:str

# class teacherpatch(BaseModel):
#     name=Optional[str]
#     suject=Optional[str]
#     email=Optional[str]

# class feedbackform(BaseModel):
#     student_id:int
#     teacher_id:int
#     feedback:Text
#     rating:String

# @app.post("/students")
# def create_student(data:studentForm):
#     db=sessionLocal()
#     exist =db.query(student).filter(student.id==data.id,is_delete=True).first()
#     if not exist:
#         raise HTTPException(status_code=400,detail="student already exists")
#     stu=student(**data.dict())
#     db.add(stu)
#     db.commit()
#     db.refresh(stu)
#     return {"message":"student created successfully"}

# @app.get("/students")
# def get_details():
#     db=sessionLocal()
#     return db.query(student).filter(is_active==True).all()

# @app.get("/students/{id}")
# def getbyid(id:int,data:studentForm):
#     db=sessionLocal()
#     stu=db.query(student).filter(student.id=data.id,student.is_active==True).first()
#     return stu

# @app.put("/students/{id}")
# def update_all(id:int,data:studentForm):
#     db=sessionLocal()
#     stu=db.query(student).filter(student.is_active==True).first()
#     if not stu:
#         raise HTTPException(status_code=404,detail="students exits")
#     for key,value in data.dict.items():
#         setattr(stu,key,value)
#         db.commit()
#         return {"message":"updated all values scussfully"}

# @app.patch("/stdeunts/{id}")
# def update_few(id:int,data:studentpatch):
#     db=sessionLocal()
#     stu=db.query(student).filter(student.id==data.id).first()
#     if not stu:
#         raise HTTPException(status_code=404,detail="student already exists")
#     for key,value in data.dict(exclude_unset=True).items():
#         setattr(stu,key,value)
#         db.commit()
#         return {"message":"student_details updated "}

# @app.delete("/students/soft/{id}")
# def delete_soft(id:int,data:studentForm):
#     db=sessionLocal()
#     stu=db.query(student).filter(student.id==data.id).first()
#     if not stu:
#         raise HTTPException(status_code=404,detail="student already exists")
#     stu.is_active=False
#     return {"message":"soft deleted opration performed"}

# @app.delete("/students/hard/{id}")
# def delete_hard(id:int,data:studentForm):
#     db=sessionLocal()
#     stu=db.query(student).filter(student.id==data.id)
#     if not stu:
#         raise HTTPException(status_code=404,detail="student already exists")
#     db.delete(stu)
#     db.commit()
#     return{"message":"stuendt data deleted permanatly"}

# #________teachers____________
# @app.post("/teachers")
# def create_teacher(data:teacherform):
#     db=sessionLocal()
#     teacher=teachers(**data(dict))
#     db.add(teacher)
#     db.commit()
#     db.refresh(teacher)
#     return {"message":"teacher is created"}

# @app.get("/teachers")
# def get_details():
#     db=sessionLocal()    
#     return db.query(Teacher).filter(Teacher.is_active==True).filter

# @app.get("/teacher/{id}")
# def get_details_id(id:int,data:teacherform):
#     db=sessionLocal()
#     t=db.query(Teacher).filter(Teacher.id==data.id,teacher.is_active==True).first()
#     return t

# @app.put("/teachers/{id}")
# def update_all(id:int,data:teacherform):
#     db=sessionLocal()

#     t=db.query(Teacher).filter(Teacher.id==data.id,teacher.is_active==True).first()
#     if not t:
#         raise HTTPException(status_code=404,detail="teacher doestnot exists")
#     for k,v in data.dict().items():
#         setattr(t,k,v)
#         db.commit()
#         return {"message":"teacher upadted _all successfully"}

# @app.patch("/teacher/{id}")
# def update_few(id:int,data:teacherpatch):
#     db=sessionLocal()
#     t=db.query(Teacher).filter(Teacher.id==data.id,Teacher.is_active==True).first()
#     if not t:
#         raise HTTPException(status_code=404,detail="teacher doestnot exists")
#     for k,v in data.dict(exclude_unset=True).items():
#         setattr(t,k,v)
#         db.commit()
#         return {"message":"teacher updated successfully"}

# @app.delete("/teachers/soft/{id}")
# def delete_soft(id:int,data:teacherform):
#     db=sessionLocal()
#     t=db.query(Teacher).filter(Teacher.id==data.id).first()
#     if not t:
#         raise HTTPException(status_code=404,detail="teacher doestnot exists")
#     t.is_active=False
#     db.commit()
#     return {"message":"performed soft delete"}

# @app.delete("teachers/hard/{id}")
# def delete_hard(id:int,data:teacherform):
#     db=sessionLocal()
#     t=db.query(Teacher).filter(Teacher.id==data.id).first()
#     if not t:
#         raise HTTPException(status_code=404,detail="teacher doestnot exists")
#     db.delete(t)
#     db.commit()
#     return {"message":"performed hard delete"}

# #____feedback___
 
# @app.post("/feedbacks")
# def create_feedback(data:feedbackform):
#     db=sessionLocal()
#     if not db.query(student).filter(student.id == data.student_id, student.is_active == True).first():
#         raise HTTPException(404, "Student not found")

#     if not db.query(Teacher).filter(Teacher.id == data.teacher_id, Teacher.is_active == True).first():
#         raise HTTPException(404, "Teacher not found")
#     fb=Feedback(**data.dict())
#     db.add(fb)
#     db.commit()
#     db.refresh(fb)
#     return {"message":"feedback created"}

# @app.get("/feedbacks")
# def get_all(data:feedbackform):
#     db=sessionLocal()
#     f=db.query(Feedback).filter(Feedback.id==data.id)
