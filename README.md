# GEN AI TASK (39)

## Student Details
Name: THULASI RAM R

## Assignment
Assignment 39 - GenAI App Deployment

## What this covers
deploying a working app to two different free hosting platforms -
Streamlit Cloud and Hugging Face Spaces - and comparing the two.

## Why this specific app (movie recommender)
this assignment is about deployment, not building new ai logic, so i
reused a simple self-contained app instead of something needing ollama
or a paid api. streamlit cloud and hf spaces are both stateless cloud
containers - they cant run a local ollama server in the background for
you, so any app depending on ollama genuinely cant be deployed this
way without switching to a hosted api instead. a plain scikit-learn
based recommender (tf-idf + cosine similarity, no external api at all)
deploys cleanly on both platforms with zero extra setup.

## Files
- app.py - the streamlit app
- movies.csv - a small dataset of 20 short made up movie descriptions
- requirements.txt
- README.md

## Part 0 - Test it locally first (Windows)

1. open this folder in VS Code, open a terminal (Terminal > New Terminal)

2. create a virtual environment:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
if blocked:
```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

3. install requirements:
```powershell
python -m pip install -r requirements.txt
```

4. run it locally to confirm it works before deploying anywhere:
```powershell
streamlit run app.py
```
pick a movie from the dropdown, click "get recommendations", confirm
it shows a list of similar movies.

## Task 1 - Deploy on Streamlit Cloud

1. create a github repo (if you dont have git set up on windows yet,
   download it from https://git-scm.com/download/win first)

2. push this folder to github:
```powershell
git init
git add .
git commit -m "movie recommender app"
```
then create a new empty repo on github.com, copy the remote url it
gives you, and run:
```powershell
git remote add origin https://github.com/your-username/your-repo-name.git
git branch -M main
git push -u origin main
```

3. go to https://share.streamlit.io and sign in with your github account

4. click "New app", pick your repo, branch (main), and set the main
   file path to `app.py`

5. click "Deploy" - it takes a minute or two to build

6. once its live, streamlit gives you a url like
   `https://your-app-name.streamlit.app` - open it and test the same
   way you did locally (pick a movie, click the button, check it shows
   recommendations)

## Task 2 - Deploy on Hugging Face Spaces

1. go to https://huggingface.co and sign up/log in (free)

2. click your profile icon > "New Space"

3. give it a name, choose "Streamlit" as the Space SDK, choose public,
   click "Create Space"

4. you can either:
   - connect the same github repo from task 1, or
   - just upload app.py, movies.csv, and requirements.txt directly
     through the Space's "Files" tab (drag and drop works)

5. hugging face spaces expects a specific README.md format at the top
   of the file with some metadata - add this at the very top of your
   README.md (above everything else):
```yaml
---
title: Movie Recommender
emoji: 🎬
colorFrom: blue
colorTo: green
sdk: streamlit
app_file: app.py
pinned: false
---
```

6. it automatically builds and deploys once the files are there - give
   it a minute or two, then open the space's url and test it the same
   way (pick a movie, click the button, check recommendations show up)

## Task 3 - Compare Deployment Platforms

**1. Streamlit Cloud vs Hugging Face Spaces**
both let you deploy a streamlit app for free directly from a github
repo (or manual upload for spaces), and both give you a live public
url once deployed. streamlit cloud is built specifically around
streamlit apps and nothing else, while hugging face spaces supports
several different app types (streamlit, gradio, docker, static html),
with streamlit being just one option among those.

**2. Pros & cons of each**

Streamlit Cloud:
- pro: setup is very streamlit-specific and simple, deploying feels
  like the most "native" fit since streamlit cloud is made by the same
  company that makes streamlit itself
- con: only supports streamlit apps, cant be used for a different kind
  of app (like a plain flask api or a gradio app)

Hugging Face Spaces:
- pro: since it also supports gradio and docker, its more flexible if
  a project might switch frameworks later, and its already part of the
  huggingface ecosystem (easy to connect to models/datasets already
  hosted there)
- con: needs that extra yaml metadata block at the top of the readme
  that streamlit cloud doesnt require, which is easy to miss the first
  time and can cause the space to not build correctly

**3. When to use which**
id lean toward streamlit cloud for a quick, streamlit-only project
thats meant to just be shared as a working demo, since setup is
slightly more direct. id lean toward hugging face spaces if the
project already involves other huggingface resources (a hosted model,
a dataset from the hub), or if there's a chance the app might later
switch to gradio or need a custom docker setup instead of staying pure
streamlit.

## Notes / what i learned
had to actually think about what kind of app was even deployable here
- an ollama-based chatbot from an earlier assignment genuinely
wouldnt work on either of these platforms, since neither lets you run
a background local llm server. that's a real, useful thing to know
before trying to deploy any of my other assignments this way - only
apps calling an actual hosted api (or ones with no external
dependency at all, like this recommender) are realistic candidates for
this kind of free cloud deployment.

## Important note on testing
i tested this app locally and confirmed it actually starts and serves
correctly (real http request, got a 200 response back) and that the
recommendation logic genuinely returns different, sensible results
for different movies - not just placeholder output. i have not
personally deployed it to streamlit cloud or hugging face spaces yet
myself, since that requires my own github/huggingface accounts - the
steps above are exactly what needs to be done to actually complete
tasks 1 and 2 for real.
## Live DEmo
[movie recommender app](https://movierecommender-cnracoybiz2xpjh6nhwbmj.streamlit.app/)