# Ex.05 Complex Problem: Restaurant Website
## Date:12.12.2026

## AIM:
To develop a static Restaurant website to display the food items and services provided by them.

## DESIGN STEPS:

### Step 1:
Requirement collection.

### Step 2:
Creating the layout using HTML and CSS.

### Step 3:
Updating the sample content.

### Step 4:
Choose the appropriate style and color scheme.

### Step 5:
Validate the layout in various browsers.

### Step 6:
Validate the HTML code.

### Step 7:
Publish the website in Localhost.

## PROGRAM:
```
welcome.html
<html>
    <head>
        <link href="welcome.css" rel="stylesheet">
    </head>
    <body
    <header>
            <a href="welcome.html">WELCOME</a>
            <a href="menu.html">MENU</a>
            <a href="contact.html">CONTACT</a>
            <a href="admin.html">ADMIN</a>
        </header>
        <nav class="sucan">
        <h1 class="title">ANINI'S CAFE</h1>
        <p class="intro">we all welcome you</p>
        </nav>
         <footer class="footer"> 
            @dharsiniragu(26005256)
        </footer>
    </body>
</html>

welcome.css
body 
{
    margin: 0;
    background-image:url(images.jpg);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    font-family:"Times New Roman";
    color:white;
}

header
{
    background-color:white;
    padding: 18px;
    width: 37%;
    position:fixed;
    top: 0;
    right: 0;
    display: flex;
    justify-content: space-around;
}


header a 
{
    color:grey;
    text-decoration: none;
    font-size: 18px;
    font-family:gulfs display;
    font-weight: bold;
}
.sucan 
{
    padding: 30px;
}


.title
{
    font-size: 130px;
    color:brown;
    margin: 0;
    font-weight: bold;
}

.intro 
{
    text-align:center;
    font-size: 50px;
    margin: 30px;
}
footer 
{
    background-color:green;
    color:white;
    text-align: center;
    position: fixed;
    width: 100%;
    bottom:0;
}

menu.html

<html>
<head>
    <title>ANINI'S CAFE</title>

    <link rel="stylesheet" href="menu.css">
</head>
<body>
    <header>
         <a href="welcome.html">WELCOME</a>
            <a href="menu.html">MENU</a>
            <a href="contact.html">CONTACT</a>
            <a href="admin.html">ADMIN</a>
    </header>
    <h1>CAFE LIST</h1>
    <nav class="cards">
       <nav class="card"><img src="OIP.jpg">
    <h2>ESPRESSO</h2><p>₹120</p>
</nav > 
        <nav class="card">
            <img src="OIP.webp">
            <h2>ICE CREAM</h2>
            <P>₹80</P>
        </nav >
         <nav class="card">
            <img src="fresh-pastry-on-table-free-photo.jpg">
            <h2>ICE CREAM</h2><P>₹150</P> 
         </nav >
         <nav class="card">
            <img src="OIP (1).webp">
            <h2>CAKE</h2> <P>₹200</P>
         </nav>
         </nav>
        <footer>
           @dharsiniragu(26005256)
        </footer>
     
       
</body>
</html>
menu.css
body 
{
    margin: 0;
    background-image: url(images.jpg);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;

}

header
{
    background-color: gray;
    padding: 18px;
    width: 37%;
    position: fixed;
    top: 0;
    right: 0;
    display: flex;
    justify-content: space-around;
}


header a 
{
    color:white;
    text-decoration: none;
    font-size: 18px;
    font-family:gulfs display;
    font-weight: bold;
}
h1
{
  color:burlywood;
  font-size: 70px;
  margin: 22px 0 10px;
}
.cards {
  display: flex;
  flex-direction: row;
  gap: 24px;
  justify-content: center;
  margin: 36px auto 0;
 
}
.card {
  background:(255, 248, 232, 0.96);
  color:white;
  width: 220px;
  padding: 12px 12px 18px;
  border-radius: 16px;
  text-align: center;
}
.card img
{
 width: 100%;
 height:160px;

}
footer 
{
    background-color:green;
    color:white;
    text-align: center;
    position: fixed;
    width: 100%;
    bottom:0;
}

contact.html
html>
<head>
    <title>ANINI'S CAFE</title>

    <link rel="stylesheet" href="contact.css">
</head>
<body>
    <header>
         <a href="welcome.html">WELCOME</a>
            <a href="menu.html">MENU</a>
            <a href="contact.html">CONTACT</a>
            <a href="admin.html">ADMIN</a>
    </header>
    <h1>contact</h1>
        <nav class="info">
            <h3>our sight</h3>
            <p>guva,
                <br>26/26,mango street,
                <br>apple,
                <br>USA.
            </p>
            <h3>Email ID:</h3>
            <p>guva11@gmail.com</p>

            <h3>Phone:</h3>
            <p>5265895655</p>
            
            <h3>FOR ORDER:</h3>
            <P>WWW.guva.in.com</P>
</nav>
<footer>
 @dharsiniragu(26005256)
</footer>
 </body>
 </html>
 contact.css
 body
{
    margin: 0;
    background-image:url(images.jpg);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
header
{
    background-color:white;
    padding: 18px;
    width: 37%;
    position:fixed;
    top: 0;
    right: 0;
    display: flex;
    justify-content: space-around;
}

header a 
{
    color:black;
    text-decoration: none;
    font-size: 18px;
    font-family:Pacifico;
    font-weight: bold;
}
.info 
{
  
  margin: auto;
  padding: 28px 36px;
  border-radius: 18px;
 
}
h1
{
  color:white;
  font-size: 60px;
  margin: 22px 0 10px;
  text-align:center;
}
.info h3 
{
  color:white;
  font-size: 25px;
  margin: 22px 0 10px;
}

footer 
{
    background-color:green;
    color: white;
    text-align: center;
    position: fixed;
    width: 100%;
    bottom:0;
}
.info p 
{
    color:white;
    font-size: 18px;
    line-height: 1.55;
}

admin.html
<html>
<head>
    <title>ANINI'S CAFE</title>

    <link rel="stylesheet" href="admin.css">
</head>
<body>
    <header>
         <a href="welcome.html">WELCOME</a>
            <a href="menu.html">MENU</a>
            <a href="contact.html">CONTACT</a>
            <a href="admin.html">ADMIN</a>
    </header>
    <h1>OUR TEAM</h1>
    <nav class="cards">
        <nav class="card">
            <img src="mine.jpeg"><br>
            <h3>Dharsini ragu</h3><br>
            <p>Host</p>
        </nav>
        <nav class="card">
            <img src="Screenshot 2026-09-22 202011.png"><br>
            <h3>Muruga</h3><br>
            <p>supporter</p><br>
        </nav>
            <nav class="card">
                <img src="images (1).jpg"><br>
                <h3>Ninja Hattori-kuni</h3><br>
                <p>HR manager</p><br>
            </nav>
            <nav class="card">
                <img src="images (2).jpg"><br>
                <h3>Minions</h3><br>
                <p> Head chef</p><br>
        </nav>
        </nav>
    <footer> @dharsiniragu(26005256)</footer>
    </body>
    </html>
    admin.css
    body 
{
    margin: 0;
    background-image: url(images.jpg);
    background-size: cover;
    background-position: center;
    background-attachment: fixed;

}

header
{
    background-color:white;
    padding: 18px;
    width: 37%;
    position: fixed;
    top: 0;
    right: 0;
    display: flex;
    justify-content: space-around;
}


header a 
{
    color:black;
    text-decoration: none;
    font-size: 18px;
    font-family:gulfs display;
    font-weight: bold;
}
h1
{
  color:burlywood;
  font-size: 70px;
  margin: 22px 0 10px;
}
.cards {
  display: flex;
  flex-direction: row;
  gap: 24px;
  justify-content: center;
  margin: 36px auto 0;
 
}
.card {
  background:white (255, 248, 232, 0.96);
  color:white;
  width: 220px;
  padding: 12px 12px 18px;
  border-radius: 16px;
  text-align: center;
}
.card img
{
 width: 100%;
height: 200px;
image-size: cover;
border-radius: 10px;
}
.h3
{
  color:white;
  font-size: 25px;
  margin: 22px 0 10px;

}
footer 
{
    background-color:green;
    color:white;
    text-align: center;
    position: fixed;
    width: 100%;
    bottom:0;
}

```

## OUTPUT:
![alt text](<Screenshot 2026-12-12 105830.png>)
![alt text](<Screenshot 2026-12-12 110026.png>)
![alt text](<Screenshot 2026-12-12 110042.png>)
![alt text](<Screenshot 2026-12-12 110101.png>)
## RESULT:
The program for designing static Restaurant website using HTML and CSS is completed successfully.
