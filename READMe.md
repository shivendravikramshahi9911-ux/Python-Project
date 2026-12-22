# StudyFlow - Student Study Planner

#### Video Demo: [YOUR_VIDEO_URL](https://youtu.be/rlZJr7afiNg?si=h9Y_Jv7boEDCndNa)

#### Description:

StudyFlow is a Python-based student study planner developed
as my final project for Harvard's CS50 Introduction to
Programming with Python course.

The purpose of this application is to help students organize
their academic responsibilities. Students can create tasks,
assign subjects, set priorities, add deadlines, and track
their study progress.

### Features

- Add new study tasks.
- View all saved tasks.
- Mark tasks as completed.
- Delete tasks using their IDs.
- Assign High, Medium, and Low priorities.
- Set task deadlines.
- Calculate overall completion percentage.
- Store tasks permanently using JSON.

### Files

**project.py:** Contains the main application and functions
for task management, progress calculation, and data storage.

**test_project.py:** Contains automated tests using pytest
to verify the application's functionality.

**tasks.json:** Stores task information so it remains
available when the application is restarted.

**requirements.txt:** Lists external dependencies required
by the project. The application itself uses Python's
standard library.

### Design Decisions

I chose a command-line interface because it allowed me to
focus on Python programming concepts rather than spending
time developing a graphical interface.

I used JSON for data storage because it is simple to read,
write, and maintain. Each task has a unique ID, making it
easier to identify, complete, and delete individual tasks.

I separated the application's functionality into multiple
functions to make the code easier to understand, test, and
maintain.

### Testing

I used pytest to test task creation, deletion, completion,
progress calculation, and JSON file operations.

These tests help verify that the main features work
correctly and handle invalid inputs appropriately.

### Conclusion

Building StudyFlow helped me apply Python concepts such as
functions, lists, dictionaries, file handling, exception
handling, modules, and automated testing in one practical
application.
