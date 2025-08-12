from flask import Flask, render_template

# AWS Elastic Beanstalk expects the app object to be named 'application'
application = Flask(__name__)

@application.route('/')
def home():
    # Pass personal details to the template
    return render_template(
        'index.html',
        name="Hetkumar Patel",
        about="I am a passionate AI and data science enthusiast, skilled in Python, Flask, and cloud deployment."
    )

if __name__ == '__main__':
    # For local testing
    application.run(host="0.0.0.0", port=5000)
