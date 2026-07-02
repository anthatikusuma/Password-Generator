from flask import Flask, render_template, request
import random

app = Flask(__name__)

def generate_password(length):
    # Ensure minimum length
    if length <= 6:
        length = 6

    # Name parts
    prefixes = ["Zyn", "Vel", "Kai", "Lun", "Rav", "Nex", "Xan", "Zan","rup","prem","prom"]
    middles  = ["a", "e", "i", "o", "u", "ar", "ex", "on", "ir","ox","or","py","ox","zx"]
    suffixes = ["ro", "trix", "zen", "vex", "nox", "ron", "vyn"]

    # Step 1: Build base name
    name = random.choice(prefixes) + random.choice(middles) + random.choice(suffixes)
    names = random.choice(prefixes) + random.choice(middles) + random.choice(suffixes)

    # Step 2: Adjust based on length
    if length <= len(name):
        # Trim if too long
        password = name[:length]
    else:
        # Add numbers to match required length
        remaining = length - len(name)
        numbers = ''.join(random.choices("0123456789", k=remaining))
        password = name + numbers + names

    return password


@app.route("/", methods=["GET", "POST"])
def home():
    password = ""
    length = 6  # default

    if request.method == "POST":
        length = int(request.form["length"])
        password = generate_password(length)

    return render_template("index.html", password=password, length=length)


if __name__ == "__main__":
    app.run(debug=True)