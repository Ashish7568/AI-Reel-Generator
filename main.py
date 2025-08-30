from flask import Flask, render_template, request
import uuid
from werkzeug.utils import secure_filename 
import os

UPLOAD_FOLDER = 'user_uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["GET", "POST"])
def create():
    myid = uuid.uuid1()
    if request.method == "POST":
        print(request.files.keys()) # This will print the keys of the files uploaded by the user in the form. Keys will be like 'file1', 'file2', etc. 
        rec_id = request.form.get("uuid")
        desc = request.form.get("text")
        input_files = []
        for key, value in request.files.items(): # This shows the key-value pairs of the files uploaded by the user. 
            print(key, value)  #Key is 'file1', 'file2', etc. and value is the file name.

            # Upload the file 
            file = request.files[key] # This will get the file from the request made by the user using POST method. Where key is the file name like 'file1', 'file2', etc. So file = request.files['file1'], which means it will get the file uploaded by the user with the name 'file1'. 
            if file:
                filename = secure_filename(file.filename) # This will secure the file name and remove any unwanted characters from the file name. 
                if(not(os.path.exists(os.path.join(app.config['UPLOAD_FOLDER'], rec_id)))): # This will check if the folder with rec_id already exists or not and if not then it will create a new folder with the rec_id. 
                    os.mkdir(os.path.join(app.config['UPLOAD_FOLDER'], rec_id)) # Here we are creating a folder with the rec_id inside the user_uploads folder.
                # Save the file with the original name in the user_uploads/rec_id folder.
                # If you want to save it with a new name, you can change the filename here.
                # For example, you can use a counter or a unique identifier.
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], rec_id, filename)) # Here we are saving the file in the user_uploads/rec_id folder with the original file name like 1.jpg, 2.png, etc.
                input_files.append(file.filename) # Here we are saving the file name in the input_files list. File names will be used later to create the input.txt file for ffmpeg processing. File names will be like 1.jpg, 2.png, etc.
                print(file.filename)  

            # Capture the description and save it to the file
            with open(os.path.join(app.config['UPLOAD_FOLDER'], rec_id, "desc.txt"), "w") as f: # This will create a desc.txt file inside the user_uploads/rec_id folder.
                f.write(desc) # Save the description text and create the desc.txt file.
        for fl in input_files: # Here fl is the file name of the uploaded file with the extension.
            print(fl)
            # Create the input.txt file for ffmpeg processing.
            with open(os.path.join(app.config['UPLOAD_FOLDER'], rec_id, "input.txt"), "a") as f: # This will create an input.txt file inside the user_uploads/rec_id folder.
                # Write the file name and duration to the input.txt file for ffmpeg processing.
                # Assuming each image will be displayed for 1 second, you can adjust this as needed.
                f.write(f"file {fl}\nduration 1\n") #This will create a file list for ffmpeg to process. 

    return render_template("create.html", myid=myid)

@app.route("/gallery")
def gallery():
    reels = os.listdir("static/reels") # List all the reels present in the static/reels folder.
    print(reels)
    return render_template("gallery.html", reels=reels) # Pass the reels list to the gallery.html template.
app.run(debug=True)