# MiniPing

MiniPing is a lightweight Flask web application for checking the availability, HTTP status, and response time of public websites.

**Note: MiniPing is not a continuous monitoring system.** It takes one-time snapshots only when the home dashboard loads or a URL is submitted.

## Features

- Checks a preset list of websites from the home dashboard
- Runs one-off checks against custom public HTTP or HTTPS URLs
- Displays response time in milliseconds
- Displays HTTP status codes for manual URL checks
- Rejects private, local, credential-bearing, and nonstandard-port URLs
- Redirect responses are reported rather than followed
- Supports light and dark themes

## How It Works

The home dashboard sends a request to `/ping` for each preset URL. JavaScript displays the response time and uses a green-to-red color scale to represent latency. A successful HTTP status is between `200` and `399`; other statuses or failed requests are shown as errors.

The "Check a URL" page submits a form to `/check`. The Flask backend validates the submitted URL, sends a timed HTTP request, and returns the HTTP status code and elapsed time.

Manual checks:

- Accept only HTTP or HTTPS URLs.
- Allow port `80` for HTTP and port `443` for HTTPS.
- Require a publicly routable hostname.
- Reject usernames, passwords, and private or local addresses.
- Disable redirect following.
- Use a 3-second connection timeout and a 5-second read timeout.

## Getting Started

### Prerequisites

- Python 3.14 (the included `venv` was created with Python 3.14)
- `pip`
- Flask
- Requests
- Internet access to install dependencies and load D3.js from `d3js.org`

### Installation

```bash
git clone https://github.com/negilaxu/mini-ping.git
cd mini-ping

python -m venv venv
source venv/bin/activate
pip install flask requests
```

On Windows, activate the virtual environment with:

```bash
venv\Scripts\activate
```

### Run the Application

```bash
flask --app app run
```

Open `http://127.0.0.1:5000` in a browser.

For Flask's debug mode during development:

```bash
flask --app app --debug run
```

## Application Routes

| Route | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Displays preset websites on the home dashboard |
| `/check` | GET, POST | Displays the custom URL form and processes one-off checks |
| `/about` | GET | Displays information about MiniPing |
| `/ping` | GET | Accepts a `url` query parameter and returns JSON with its status and response time |

Example dashboard API request:

```text
/ping?url=https://example.com
```

Example response:

```json
{
  "url": "https://example.com",
  "code": 200,
  "speed": 142
}
```

## Project structure

```text
mini-ping/
├── app.py
├── static/
│   ├── script.js
│   ├── style.css
│   ├── base.css
│   └── favicon.svg
├── templates/
│   ├── layout.html
│   ├── home.html
│   ├── check.html
│   └── about.html
├── .gitignore
└── README.md
```

### Key Files

- `app.py` - Flask application, routes, public URL validation, and HTTP checks.
- `static/script.js` - Dashboard requests, response-time display, latency colors, and theme switching.
- `static/style.css` - Main layout, responsive styles, theme variables, and component styles.
- `static/base.css` - Browser CSS reset and global sizing rules.
- `static/favicon.svg` - MiniPing browser icon.
- `templates/layout.html` - Shared navigation, theme controls, D3.js loading, and page structure.
- `templates/home.html` - Preset website dashboard panels.
- `templates/check.html` - Custom URL submission form and results.
- `templates/about.html` - Project overview and feature description.

## Technologies

- Python
- Flask
- Requests
- Jinja templates
- HTML and CSS
- JavaScript
- D3.js for dashboard latency scaling

## Limitations

- A check represents the result of a single request, not ongoing uptime history.
- Results may vary with network conditions and server response time.
- The `/ping` endpoint is used for dashboard checks and is not a historical monitoring service.
- Manual checks do not follow redirects.
- Flask's built-in development server is intended for development, not production serving.
