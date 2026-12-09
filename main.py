from flask import Flask, jsonify
app = Flask(__name__)
@app.route(&#39;/&#39;)
def home():
return jsonify({
&quot;message&quot;: &quot;Welcome to Cloud Computing Web Service on Replit!&quot;
})
@app.route(&#39;/info&#39;)
def info():
return jsonify({
&quot;course&quot;: &quot;Cloud Computing&quot;,
&quot;service&quot;: &quot;Flask Web Service&quot;,
&quot;status&quot;: &quot;Web service running successfully on Replit!&quot;
})
if __name__ == &#39;__main__&#39;:
app.run(host=&#39;0.0.0.0&#39;, port=5000)