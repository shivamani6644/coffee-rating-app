# Coffee Rating Application

A simple Flask web application that allows users to vote for their favorite coffee. The application stores and updates vote counts using SQLite.

## Features

* Display a list of coffee items
* Vote for your favorite coffee
* Vote counts are stored in SQLite
* Dynamic vote updates
* Simple and user-friendly interface

## Technologies Used

* Python
* Flask
* SQLite
* HTML
* CSS

## Project Structure

```text
coffee-rating-app/
│
├── app.py
├── coffee.db
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── README.md
```

## Installation

```bash
pip install flask
```

## Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. The application displays a list of coffee types.
2. Users click the Vote button.
3. The vote count increases.
4. The updated count is saved in the SQLite database.

## Author

shivamani
