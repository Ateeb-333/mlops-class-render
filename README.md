# MLOps class deployment on Render

This Docker package serves the existing scikit-learn model with FastAPI. Use the bundled synthetic example for this class demo.

## Run locally in Docker

From a terminal in this folder:

```sh
docker build -t mlops-triage .
docker run --rm -p 127.0.0.1:8000:7860 mlops-triage
```

Open [local Swagger](http://127.0.0.1:8000/docs) or run the verification client from another terminal using `http://127.0.0.1:8000` as its argument. The container runs as UID 1000 and binds to Render’s PORT when set, with 7860 as its default.

## Create the Free Render service

1. Unzip this package. Put the contents of the `mlops-render` folder at the root of a GitHub repository, including `.dockerignore` and both files in `artifacts/`. A private repository works when the Render GitHub connection has access.
2. In the [Render Dashboard](https://dashboard.render.com/), choose **New → Web Service** and connect that repository. Select the branch you pushed.
3. Set **Language** to **Docker**, select the **Free** instance type, and leave the root directory and Docker command at their defaults. Use `./Dockerfile` as the Dockerfile path and `/health` as the health check path. No environment variables or Redis instance are required.
4. Select **Deploy Web Service** and wait for the service to become live. Copy the actual public service URL from Render. Free services may take around a minute to wake after being idle.

[Render’s Docker deployment guide](https://render.com/docs/docker) · [Render’s Free instance details](https://render.com/docs/free)

## Verify the live prediction and collect submission evidence

1. Append `/docs` to the actual public service URL and open it. Expand **POST /predict**, choose **Try it out**, and click **Execute**. The schema includes the bundled example. If the request editor shows placeholder values, paste the contents of `sample.json`.
2. Confirm the Swagger **Server response** shows code **200** and a JSON prediction. On a Mac, press **Shift–Command–4** and capture the browser URL, the request URL, and the 200 response. Use the live Render service for this screenshot.
3. Run the verification client from this folder using the actual URL. If the service is waking up, wait for its Swagger page to load and rerun the client.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-client.txt
.venv/bin/python verify.py https://YOUR-SERVICE.onrender.com
```

Submit the Render service URL, its direct `/docs` URL, and the screenshot together.
