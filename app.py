from flask import Flask, render_template, request
import hashlib

app=Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
  hash_result=None

  if request.method=="POST":
    text = request.form["text"]
    algorithm=request.form["algorithm"]

    h=hashlib.new(algorithm)
    h.update(text.encode())
    hash_result=h.hexdigest()

  return render_template("index.html", hash_result=hash_result)

if __name__=="__main__":
  app.run(debug=True)

