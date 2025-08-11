# How to Deploy a Flask App Using Gunicorn to App Platform

*The author selected the [COVID-19 Relief Fund](https://www.brightfunds.org/funds/write-for-donations-covid-19-relief-fund) to receive a donation as part of the [Write for DOnations](https://do.co/w4do-cta) program.*

### Introduction

In this guide, you will build a [Python](/community/tutorial_series/how-to-code-in-python-3) application using the [Flask](https://palletsprojects.com/p/flask/) microframework on DigitalOcean's App Platform. Flask is a Python-based microframework that is popular with web developers, given its lightweight nature and ease of use.

This tutorial will focus on deploying a Flask app to App Platform using [gunicorn](https://gunicorn.org/). Gunicorn is a Python WSGI HTTP Server that uses [a pre-fork worker model](https://docs.gunicorn.org/en/stable/design.html). By using gunicorn, you'll be able to serve your Flask application on more than one thread.

## Prerequisites

To complete this tutorial, you'll need:

* A [DigitalOcean](/) account.
* A [GitHub account](https://github.com/).
* Python3 installed on your local machine. You can follow the following tutorials for installing Python on [Windows](/community/tutorials/how-to-install-python-3-and-set-up-a-local-programming-environment-on-windows-10), [Mac](/community/tutorials/how-to-install-python-3-and-set-up-a-local-programming-environment-on-macos), or [Linux](/community/tutorials/how-to-install-python-3-and-set-up-a-programming-environment-on-ubuntu-20-04-quickstart).
* A text editor. You can use [Visual Studio Code](https://code.visualstudio.com/download) or your favorite text editor.

**Note:** If you are looking for a general introduction to the Python programming language, our tutorial series, [How To Code in Python](/community/tutorial_series/how-to-code-in-python-3), is a great place to start.

## Step 1 — Creating a Python Virtual Environment for your Project

Before you get started, you need to set up your Python developer environment. You will install your Python requirements within a virtual environment for easier management.

First, let's create a project directory for our code and `requirements.txt` file to be stored in and change into that directory. Run the following commands:

```bash
mkdir flask-app
cd flask-app
```

Next, create a directory in your home directory that you can use to store all of your virtual environments:

```bash
mkdir ~/.venvs
```

Now create your virtual environment using Python:

```bash
python3 -m venv ~/.venvs/flask
```

This will create a directory called `flask` within your `.venvs` directory. Inside, it will install a local version of Python and a local version of `pip`. You can use this to install and configure an isolated Python environment for your project.

Before you install your project's Python requirements, you need to activate the virtual environment.

Use the following command:

```bash
source ~/.venvs/flask/bin/activate
```

Your prompt will change to indicate that you are now operating within a Python virtual environment. It will look something like this: `(flask)user@host:~$`.

With your virtual environment active, install Flask and gunicorn using the local instance of `pip`:

```bash
pip install Flask gunicorn
```

**Note:** When the virtual environment is activated (when your prompt has `(flask)` preceding it), use `pip` instead of `pip3`, even if you are using Python 3. The virtual environment's copy of the tool is always named `pip`, regardless of the Python version.

Now that you have the flask package installed, you will need to save this requirement and its dependencies so App Platform can install them later.

Do this now using `pip` and then saving the information to a `requirements.txt` file:

```bash
pip freeze > requirements.txt
```

You now have all of the software needed to start a Flask app. You are almost ready to deploy.

## Step 2 — Creating a Minimal Flask App

In this step, you will build a standard *Hello Sammy!* Flask application. You won't focus on the mechanics of Flask outside of how to deploy it to App Platform. If you wish to deploy another application, the following steps will work for a wide range of Flask applications.

Using your favorite text editor, open a file named `app.py`:

```bash
nano app.py
```

Now add the following code to the file:

**app.py**
```python
from flask import Flask
app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello Sammy!'
```

This code is the standard *Hello World* example for Flask with a slight modification to say hello to your favorite shark. For more information about this file and Flask, visit the [official Flask documentation](https://flask.palletsprojects.com/en/1.1.x/quickstart/).

You have written your application code. Now you will configure the Gunicorn server.

## Step 3 — Setting Up Your Gunicorn Configuration

Gunicorn is a Python WSGI HTTP server that many developers use to deploy their Python applications. This WSGI (Web Server Gateway Interface) is necessary because traditional web servers do not understand how to run Python applications. For your purposes, a WSGI allows you to deploy your Python applications consistently. You can also configure multiple threads to serve your Python application, should you need them. In this example, you will make your application accessible on port `8080`, the standard App Platform port. You will also configure two worker-threads to serve your application.

Open a file named `gunicorn_config.py`:

```bash
nano gunicorn_config.py
```

Now add the following code to the file:

**gunicorn_config.py**
```python
bind = "0.0.0.0:8080"
workers = 2
```

This is all you need to do to have your app run on App Platform using Gunicorn. Next, you'll commit your code to GitHub and then deploy it.

## Step 4 — Pushing the Site to GitHub

DigitalOcean's App Platform deploys your code from GitHub repositories. This means that you must get your site in a `git` repository and then push that repository to GitHub.

First, initialize your project directory containing your files as a `git` repository:

```bash
git init
```

When you work on your Flask app locally, certain files get added that are unnecessary for deployment. Let's exclude those files using Git's ignore list. Create a new file called `.gitignore`:

```bash
nano .gitignore
```

Add the following code to the file:

**.gitignore**
```
*.pyc
```

Save and close the file.

Now execute the following command to add files to your repository:

```bash
git add app.py gunicorn_config.py requirements.txt .gitignore
```

Make your initial commit:

```bash
git commit -m "Initial Flask App"
```

Your files will commit:

```
Output

[master (root-commit) aa78a20] Initial Flask App
 4 files changed, 18 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 app.py
 create mode 100644 gunicorn_config.py
 create mode 100644 requirements.txt
```

Open your browser and navigate to [GitHub](https://github.com/), log in with your profile, and create a new repository called `flask-app`. Create an empty repository without a `README` or license file.

Once you've created the repository, return to the command line and push your local files to GitHub.

First, add GitHub as a remote repository:

```bash
git remote add origin https://github.com/your_username/flask-app
```

Next, rename the default branch `main`, to match what GitHub expects:

```bash
git branch -M main
```

Finally, push your `main` branch to GitHub's `main` branch:

```bash
git push -u origin main
```

Your files will transfer:

```
Output

Enumerating objects: 6, done.
Counting objects: 100% (6/6), done.
Delta compression using up to 8 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (6/6), 1.20 KiB | 77.00 KiB/s, done.
Total 6 (delta 0), reused 0 (delta 0)
To github.com:MasonEgger/flask-app.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

Enter your GitHub credentials when prompted to push your code.

Your code is now on GitHub and accessible through a web browser. Now you will deploy your app to DigitalOcean's App Platform.

## Step 5 — Deploying to DigitalOcean with App Platform

Once you push the code, visit [The App Platform Homepage](https://cloud.digitalocean.com/apps) and click **Launch Your App**. A prompt will request that you connect your GitHub account:

![Connect GitHub account](https://assets.digitalocean.com/articles/hugo_app_platform/v14U71H.png)

Connect your account and allow DigitalOcean to access your repositories. You can choose to let DigitalOcean access all of your repositories or just to the ones you wish to deploy.

![Allow repository access](https://assets.digitalocean.com/articles/hugo_app_platform/groxJwu.png)

Click **Install and Authorize**. GitHub will return you to your DigitalOcean dashboard.

Once you've connected your GitHub account, select the `your_account/flask-app` repository and click **Next**.

![Choose your repository](https://assets.digitalocean.com/articles/67614/pdJS4kZ.png)

Next, provide your app's name, choose a region, and ensure the `main` branch is selected. Then ensure that **Autodeploy code changes** is checked. Click **Next** to continue.

![Choose a name, region, and branch](https://assets.digitalocean.com/articles/67614/qv9DYSe.png)

DigitalOcean will detect that your project is a Python app and will automatically populate a partial **Run** command.

![Python Application detected and partial run command populated](https://assets.digitalocean.com/articles/django-app-platform/KJ2Xmdk.png)

Click the **Edit** link next to the **Build** and **Run** commands to complete the build command.

Your completed build command needs to reference your project's WSGI file. In this example, this is at `app:app`.

Replace the existing command with the following:

```bash
gunicorn --worker-tmp-dir /dev/shm app:app
```

![Completing the run command](https://assets.digitalocean.com/articles/67614/2P7grF6.png)

Click **Next**, and App Platform will direct you to the **Finalize and Launch** screen. Here you'll choose your plan. Be sure to select the plan that fits your needs, whether in **Basic App** or **Professional App**. Click **Launch App** at the bottom. Your app will build and deploy:

![App building and deploying](https://assets.digitalocean.com/articles/67614/2WDJ0Ud.png)

Once your app finishes deploying, click on the link to your app provided by App Platform. This link will take you to your *Hello Sammy* page.

![Initial Flask App](https://assets.digitalocean.com/articles/67614/78cbsGA.png)

You now have a Flask app deployed to App Platform. Make and push any changes to GitHub, and App Platform will automatically deploy them.

## Conclusion

In this tutorial, you set up a Flask app and deployed it using DigitalOcean's App Platform. Any changes you commit and push to your repository will trigger a new deployment. This means you can spend more time focusing on your code and expanding your application.

You can find the example code for this tutorial in the [DigitalOcean Sample Images Repository](https://github.com/digitalocean/sample-flask).

The example in this tutorial is a minimal Flask app. Your project might have more applications and features, but the deployment process will be the same.

[![Creative Commons](https://www.digitalocean.com/api/static-content/v1/images?src=%2F_next%2Fstatic%2Fmedia%2Fcreativecommons.c0a877f1.png&width=384)](https://creativecommons.org/licenses/by-nc-sa/4.0/)This work is licensed under a Creative Commons Attribution-NonCommercial- ShareAlike 4.0 International License.