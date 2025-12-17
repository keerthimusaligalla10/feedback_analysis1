#------------------create a student feedback form------------------------------------
#1 .frontend --> html page(which include the fields like student data,teachers data ,feedback data
#if not in the list then add student or teachers information 2.according to marks which student gets feedback from which teacher)
#2 .write a python code for the workflow 
#3 .write 3 apis 1,student,2.teachers3.feedbacks and perform all the crud operations
#4 .types of apis what apis we are using and why and its purpose
#4. creting a schema in the database,creating tables in the schema having 50 records store and manupulate
#5.student having student_id,student_name,student_class,subjects,marks
#6.teacher table having teacher_id,teacher_name,subject_teaches,and what feedback she gives to the student according to marks of the student
#7.feeback table having feedback given by teacher to the student when the marks are varying from 80-100(very good keep it up) 50-70(needs improvement) 0-40(poor) to which student
#feedbacks are given by taechers and the given feedback analysis are nlp parsed and give rating accordingly (understand the sentence tokensize it parse acoordingly)
#for 80-100 give 5star rating next average,next poor
# add atleast 50 records for each
#connect the db accordingly create logs messages in the code for better understanding of what is the opration going on
#-----validations------
#1.phone_no of the students and teachers  must not be duplicated
#2.phone_no must be in 10 digits
#3.marks range should be in 0-100
#4.name must be in text format not in other datatypes no special characters
#5.feedback must be in the text format
#6.id must be unique for every student and evry teacher
#8.testing in postman