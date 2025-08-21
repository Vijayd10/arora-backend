# IBM Code Engine Backend

This is a simple Flask backend ready for deployment on **IBM Code Engine**.

## End-to-End Setup

### 1. Push Code to GitHub
1. Create a new GitHub repository.
2. Upload these files (`app.py`, `requirements.txt`, `Dockerfile`, `README.md`) to the repository.

### 2. Build Image in IBM Code Engine
1. Go to IBM Cloud -> Code Engine -> Projects.
2. Create a new project (if not already created).
3. Under **Builds**, create a new build:
   - Source: GitHub repository URL
   - Branch: main (or your branch)
   - Dockerfile: `Dockerfile`
4. Trigger the build to create a container image.

### 3. Deploy App in Code Engine
1. In Code Engine, go to **Applications** -> Create Application.
2. Select the container image you built.
3. Expose port `8080`.
4. Deploy the application.

### 4. Test
- Open the app URL provided by Code Engine.
- `/` will return a welcome JSON message.
- Send a POST request to `/predict` with JSON data to test.
