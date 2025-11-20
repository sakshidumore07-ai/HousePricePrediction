from flask import Flask, render_template, request
import pickle

app = Flask(__name__)
model = pickle.load(open("trained_model.pkl","rb"))

@app.route("/",methods=["GET","POST"])
def predict_price_view():
    if request.method =="GET":
        return render_template("predict.html")
    elif request.method =="POST":
        s = float(request.form["size"])
        b1 = int(request.form["bedrooms"])
        b2 = int(request.form["bathrooms"])
        a = int(request.form["age"])
        d = float(request.form["distance"])
        print(s, b1, b2, a, d)
        price_arr = model.predict([[s, b1, b2, a, d]])
        price = round(price_arr[0],2)
        return render_template("predict.html",pred_price=price)
if __name__ == "__main__":
    app.run(debug=True)