# 🎓 Student Marks Predictor — Streamlit Deployment

This project is built from the **uploaded `train.py`**. It uses the **same dataset,
initial weights and bias, learning rate (`0.00001`), 10,000 training epochs,
and gradient descent update formula** as the original code. No scikit-learn
model or cloud database is used.

## Files

- `train.py` — train the original model and save the weights/bias to `model.json`
- `model.json` — already trained parameters, deployed with the app
- `app.py` — Streamlit UI for inference (loads the parameters; does not retrain)
- `requirements.txt` — only Streamlit is needed
- `.streamlit/config.toml` — appearance settings

## Run on Windows

Open the project folder in VS Code, then run:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open `http://localhost:8501`.

If you change the training data or gradient descent code, run:

```powershell
.\.venv\Scripts\python.exe train.py
```

This regenerates `model.json`. Commit both the changed training script and
new model file to GitHub.

## Deploy for free

1. Create a GitHub repository, e.g. `student-marks-predictor`.
2. Upload **all files and the `.streamlit` directory** from this project to the
   repository root. The `app.py`, `requirements.txt` and `model.json` files
   must be in the repository root.
3. Sign in at https://share.streamlit.io/ with GitHub.
4. Click **Create app** → **Yup, I have an app**.
5. Select your repository, choose branch `main`, and set main file to `app.py`.
6. Click **Deploy**. Streamlit assigns a shareable `*.streamlit.app` URL.

Reference: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy

## Limitations

This is a learning demo, not a valid predictor of real student achievement.
The uploaded dataset has only 10 hand-written records and training uses the
first 8. No serious generalization or real-world validation has been done.

No personal data is stored or transmitted to any separate model API;
Streamlit's hosting processes user inputs in the deployed server process.
