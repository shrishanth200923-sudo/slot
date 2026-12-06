# Ex02 Time Table
## Date:5.12.2026

## AIM
To write a html webpage page to display your slot timetable.

## ALGORITHM
### STEP 1
Create a Django-admin Interface.

### STEP 2
Create an App inside the Django project.

### STEP 2
Create a static folder uder the created App and insert HTML code.

### STEP 3
Create a simple table using ```<table>``` tag in html with the relevant attributes.

### STEP 4
Add rows using ```<tr>``` tag.

### STEP 5
Add your course schedule using ```<td>``` tag.

### STEP 6
Execute the program using runserver command.

## PROGRAM
~~~html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Slot Time Table - SHRISHANTH S</title>
</head>
<body>

  <p>
    <img src="college_logo.jpeg" alt="Saveetha Engineering College" width="500">
  </p>

  <h3>SLOT TIME TABLE - SHRISHANTH S (26007816)</h3>

  <table border="2" cellpadding="8" cellspacing="2" bgcolor="cyan" align="left">
    <tr bgcolor="yellow">
      <th>Day/Time</th>
      <th>Monday</th>
      <th>Tuesday</th>
      <th>Wednesday</th>
      <th>Thursday</th>
      <th>Friday</th>
    </tr>
    <tr align="center">
      <th bgcolor="yellow">8-10</th>
      <td colspan="3">FREE SLOT</td>
      <td>PHY</td>
      <td>CHE</td>
    </tr>
    <tr align="center">
      <th bgcolor="yellow">10-12</th>
      <td>GER</td>
      <td>FREE SLOT</td>
      <td>FWAD</td>
      <td>FWAD</td>
      <td>PHY</td>
    </tr>
    <tr align="center">
      <th bgcolor="yellow">12-1</th>
      <td colspan="5">L U N C H</td>
    </tr>
    <tr align="center">
      <th bgcolor="yellow">1-3</th>
      <td colspan="2">FREE SLOT</td>
      <td>MAT</td>
      <td>MAT</td>
      <td>SS</td>
    </tr>
    <tr align="center">
      <th bgcolor="yellow">3-5</th>
      <td colspan="2">FREE SLOT</td>
      <td>GER</td>
      <td>CHE</td>
      <td>FWAD</td>
    </tr>
  </table>

  <br clear="all"><br>

  <table border="1" cellpadding="8" cellspacing="2">
    <tr>
      <th>S. No.</th>
      <th>Subject Code</th>
      <th>Subject Name</th>
    </tr>
    <tr><td align="center">1.</td><td>19AI414</td><td>Fundamentals of Web Application Development (FWAD)</td></tr>
    <tr><td align="center">2.</td><td>19EN612</td><td>German Basic (GER)</td></tr>
    <tr><td align="center">3.</td><td>19PH206</td><td>Physics for Information Technology (PHY)</td></tr>
    <tr><td align="center">4.</td><td>19CY205</td><td>Principles of Chemistry in Engineering (CHE)</td></tr>
    <tr><td align="center">5.</td><td>19MA201</td><td>Calculus and Matrix Algebra (MAT)</td></tr>
    <tr><td align="center">6.</td><td>19EY701</td><td>Soft Skills (SS)</td></tr>
  </table>

</body>
</html>
~~~

## OUTPUT
<img width="728" height="837" alt="image" src="https://github.com/user-attachments/assets/abbae5ea-6cb2-47a8-be6d-4d42e0b14711" />



## RESULT
The program for creating slot timetable using basic HTML tags is executed successfully.
