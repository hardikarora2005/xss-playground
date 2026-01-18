from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__)

# -------------------------
# In-memory "database" for stored XSS
# -------------------------
comments = []  # yahan hum comments store karenge (sirf memory me)


@app.route("/")
def index():
    # ye function home page wala HTML file render karega
    return render_template("index.html")


# -------------------------
# Reflected XSS page
# -------------------------
@app.route("/reflected", methods=["GET", "POST"])
def reflected():
    msg = ""
    if request.method == "POST":
        # agar POST request hai (form submit hua)
        # form se "search" naam wala input uthao
        msg = request.form.get("search", "")
    else:
        # agar GET request hai (URL ke ?search= se)
        msg = request.args.get("search", "")
    # reflected.html ko render karo, aur msg variable bhejo
    return render_template("reflected.html", msg=msg)


# -------------------------
# Stored XSS page
# -------------------------
@app.route("/stored", methods=["GET", "POST"])
def stored():
    global comments  # upar wala comments list use karne ke liye

    if request.method == "POST":
        # form se "comment" field ka data lo
        new_comment = request.form.get("comment", "")
        if new_comment:
            # bina sanitize kiye seedha store kar rahe (intentionally vulnerable)
            comments.append(new_comment)
        # comment add karne ke baad stored page par redirect
        return redirect(url_for("stored"))

    # GET request pe yahan aayega → sab comments dikha do
    return render_template("stored.html", comments=comments)


# -------------------------
# DOM XSS page
# -------------------------
@app.route("/dom")
def dom():
    # bas dom.html render karna hai, XSS browser side hoga
    return render_template("dom.html")


if __name__ == "__main__":
    # app ko run kar rahe hain, port 5000 pe
    app.run(host="0.0.0.0", port=5000, debug=True)
