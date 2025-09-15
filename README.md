# Simple Issue Tracker

This is a full-stack issue tracking application built with a Python/Flask backend and an AngularJS frontend. It allows users to create, view, search, filter, sort, and update issues.

## Features

- **CRUD Operations:** Create, Read, Update issues.
- **RESTful API:** A clean API for managing issues.
- **Dynamic Frontend:** A single-page application (SPA) for a smooth user experience.
- **Search:** Full-text search for issue titles.
- **Filtering:** Filter issues by `status`, `priority`, and `assignee`.
- **Sorting:** Sort the issue list by any column.
- **Pagination:** Efficiently browse through a large number of issues.

## Technology Stack

- **Backend:** Python 3, Flask
- **Frontend:** AngularJS (1.6), HTML, Bootstrap
- **Database:** SQLite

## Setup and Running the Project

This project is configured to run in a Nix-based environment.

1.  **Activate Environment:** The project uses a Python virtual environment. You must activate it before running any commands:
    ```bash
    source .venv/bin/activate
    ```

2.  **Install Dependencies:** The required Python packages are listed in `requirements.txt`. They are typically installed automatically when the environment is created, but you can install them manually with:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Server:** A helper script is provided to run the Flask development server on the correct port for the preview panel.
    ```bash
    ./devserver.sh
    ```
    The application will then be available in the IDE's preview panel.

## API Endpoints

The backend provides the following RESTful API endpoints for managing issues.

### Health Check

-   **Endpoint:** `GET /health`
-   **Description:** Checks if the API is running.
-   **Success Response (200 OK):**
    ```json
    {
      "status": "ok"
    }
    ```

### Get Issues

-   **Endpoint:** `GET /issues`
-   **Description:** Retrieves a paginated and filterable list of issues.
-   **Query Parameters:**
    -   `title` (string): Search for issues containing this string in the title.
    -   `status` (string): Filter by status (`open`, `in_progress`, `closed`).
    -   `priority` (string): Filter by priority (`low`, `medium`, `high`).
    -   `assignee` (string): Search for issues assigned to a specific user.
    -   `sort_by` (string): Column to sort by (e.g., `id`, `updatedAt`). Defaults to `updatedAt`.
    -   `sort_order` (string): `asc` or `desc`. Defaults to `desc`.
    -   `page` (int): The page number for pagination. Defaults to `1`.
    -   `pageSize` (int): The number of issues per page. Defaults to `10`.
-   **Success Response (200 OK):**
    ```json
    {
      "issues": [
        {
          "id": 1,
          "title": "Login button not working",
          "status": "open",
          "priority": "high",
          "assignee": "Alice",
          "createdAt": 1678886400,
          "updatedAt": 1678886400
        }
      ],
      "total": 12
    }
    ```

### Get Single Issue

-   **Endpoint:** `GET /issues/:id`
-   **Description:** Retrieves a single issue by its ID.
-   **Success Response (200 OK):**
    ```json
    {
      "id": 1,
      "title": "Login button not working",
      "status": "open",
      "priority": "high",
      "assignee": "Alice",
      "createdAt": 1678886400,
      "updatedAt": 1678886400
    }
    ```

### Create Issue

-   **Endpoint:** `POST /issues`
-   **Description:** Creates a new issue. The `id`, `createdAt`, and `updatedAt` fields are set automatically by the server.
-   **Request Body:**
    ```json
    {
      "title": "New Feature Idea",
      "status": "open",
      "priority": "low",
      "assignee": "Unassigned"
    }
    ```
-   **Success Response (201 Created):**
    ```json
    {
      "id": 13
    }
    ```

### Update Issue

-   **Endpoint:** `PUT /issues/:id`
-   **Description:** Updates an existing issue. The `updatedAt` field is automatically refreshed.
-   **Request Body:**
    ```json
    {
      "title": "Updated Feature Idea",
      "status": "in_progress",
      "priority": "medium",
      "assignee": "Bob"
    }
    ```
-   **Success Response (200 OK):**
    ```json
    {
      "message": "Issue updated"
    }
    ```
# IssueTracker
