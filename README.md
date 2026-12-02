## Playwright

A high-level API to automate web browsers

### pytest-playwright

A pytest wrapper with fixtures for Playwright to automate web browsers

### Install

**Note:** Create a virtual environment first:
```bash

# macOS / Linux
python3 -m venv .venv --prompt "project-name"
source .venv/bin/activate
```
Then choose **Quick Install** via `requirements.txt` or **Manual Install** below.

#### Quick Install

```bash
pip install -r requirements.txt
playwright install

```

#### Manual Install

```bash
pip install playwright pytest-playwright pytest-base-url pytest-html

# install browser binaries
playwright install

# install python-dotenv
pip install python-dotenv

# verify installing
playwright --version
pytest --version
```

### Running Tests Manually

```bash
# List all available pytest and plugin CLI options (including Playwright and HTML flags)
pytest --help

# Run a specific test file from your terminal
pytest file_name.py

# Run a specific test file and show print() output
pytest file_name.py -s

# Run a specific test function or class
pytest file_name.py::test_function_name

# Run with visible browser (headed mode)
pytest file_name.py --headed

# Capture screenshots for every test
pytest file_name.py --screenshot=on

# Combine flags on a single test function
pytest file_name.py::test_function_name --headed --screenshot=on

# Trace Viewer

# Record trace for each test
paytest file_name.py --tracing=on

# Reacord trace for each failure test only
paytest file_name.py --tracing=retain-on-failure

# Open the trace using
playwright show-trace test-results/tests-test-login-orangehrm-py-test-example-chromium/trace.zip
# OR
https://trace.playwright.dev
```

### Playwright Codegen

Record browser actions automatically and generate test scripts:

```bash
# Open codegen with a blank start page and inspect/copy code live
playwright codegen

# Launch codegen and save a pytest test file directly
playwright codegen [https://example.com](https://example.com) --target python-pytest -o tests/test_recorded.py

# Record with a custom desktop viewport size
playwright codegen [https://example.com](https://example.com) --viewport-size=1280,800 --target python-pytest -o tests/test_desktop.py

# Record emulating a mobile device
playwright codegen [https://example.com](https://example.com) --device="iPhone 15" --target python-pytest -o tests/test_mobile.py

# Reuse saved authentication state (cookies/storage) to skip repeated logins
playwright codegen [https://example.com](https://example.com) --save-storage=auth.json

playwright codegen [https://example.com](https://example.com) --load-storage=auth.json --target python-pytest -o tests/test_authenticated.py
```