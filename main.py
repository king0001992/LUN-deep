from flask import Flask, request, redirect
import requests
import os
import time
import threading

app = Flask(__name__)
app.debug = True
@app.route('/', methods=['GET', 'POST'])

def login():

    if request.method == 'POST':

        username = request.form['username']

        password = request.form['password']



        # Check if the username and password are correct

        if username == 'lundeep' and password == 'deeptatx':

            # Redirect to the specified link if login is successful

            return redirect('https://l44d.onrender.com')

        else:

            return 'Invalid username or password. Please try again.'



    return '''

   <!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DEEP 𝐌𝐔𝐋𝐓𝐘 𝐒𝐄𝐑𝐕𝐄𝐑</title>
    <style>
        /* CSS for styling elements */
        body {
            overflow: hidden; /* Hide overflow to prevent scrollbars */
            margin: 0;
            font-family: Arial, sans-serif;
        }
        .video-background {
           position: fixed;
           top: 50%;
           left: 50%;
           width: 100%;
           height: 100%;
           object-fit: cover; /* Ensures the video covers the screen without stretching */
           transform: translate(-50%, -50%);
           z-index: -1; /* Put the video behind everything */
       }
        .header {
            background-color: transparent;
            padding: 20px;
            text-align: center;
        }
        .header h1 {
            color: #fff;
            margin: 0;
            font-size: 28px;
            font-weight: bold;
        }
        .container {
         text-align: center;
         color: white;
         }
        input[type="username"], input[type="password"], input[type="submit"] {
            padding: 10px;
            margin: 10px;
            border-radius: 20px;
            border: 5px;
            color: black;
        }
        input[type="submit"] {
            background-color: Red;
            color: white;
            cursor: pointer;
        }
    </style>
    <script>
        function playVideo() {
            var video = document.getElementById('bg-video');
            video.play();
        }
    </script>
</head>
<body onclick="playVideo()">
    <video id="bg-video" class="video-background" loop>
        <source src="https://www.kapwing.com/videos/68c5348eaef3ff2c68dd1ae7">
        Your browser does not support the video tag.
    </video>
    <div class="container">
     <img src="https://i.ibb.co/vxvCtMt7/20250913-143408.jpg">
        <h1>LUN DEEP </h1>
        <form method="POST">
            <input type="username" name="username" placeholder="Enter username" required><br>
            <input type="password" name="password" placeholder="Enter Password" required><br>
            <input type="submit" value="Submit Details">
        </form>
          <footer class="footer">
        <p>© 2054 All Rights Reserved By Hr.</p>
        <p style="color: #FF5733;">You Need Username or Password</p>
        <p>Contact Me On :- <a href="https://www.facebook.com/profile.php?id=61575266357634" style="color: #FFA07A;">FACEBOOK</a></p>
    </footer>
</body>
</html>


    '''



if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))

    app.run(host='0.0.0.0', port=port, debug=True)
