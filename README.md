Hello team,
Today I have performed the Api examples POST and GET
in POST Request is pen and the description is Ouer pen has good quality, finally I got the 201, the saved item with id
in GET I have entered the id 1 and and get the response 201.

LOCAL DATA BASE INSTRUCTION IS 
-In PgAdmin on training_db, run: Drop table item":
RUN the application by using  the command fastapi.dev main.py
finally 
fetched the In the SQL by using the querry
SELECT * FROM item;

understand part-
I have understand that why test data must not depend on execution order , because each test should set up its own data.
if it relies on another test's data, it can fail just because the order changed , evenwhen the order is correctedd
