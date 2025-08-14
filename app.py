from flask import Flask,render_template,request,redirect,url_for
import string 
import random
app=Flask(__name__)

url_database = {}

def generate_short_id(num_chars=6):
    return ''.join(random.choices(string.ascii_letters+string.digits,k=num_chars))

@app.route('/',methods=['GET','POST'])
def index():
    if request.method=='POST':
        original_url=request.form['url']
        short_id=generate_short_id()
        url_database[short_id]=original_url
        short_url=request.host_url+short_id
        return render_template('index.html',short_url=short_url)
    return render_template('index.html',short_url=None)
    
@app.route('/<short_id>')

def redirect_to_url(short_id):
    original_url = url_database.get(short_id)
    if original_url:
        return redirect(original_url)
    return "URL not found",404

if __name__ == '__main__':
    app.run(debug=True)

        