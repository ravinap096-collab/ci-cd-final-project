 # CI/CD Tools and Practices Final Project GitHub Action Workflows

This directory will contain all the GitHub Action workflows you create in the CI/CD Tools and Practices Final Project.
name: ci-cd-final-project

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install flake8 nose

      - name: Run linter with flake8
        run: |
          flake8 service tests --count --select=E9,F63,F7,F82 --show-source --statistics

      - name: Run unit tests with nosetests
        run: |
          nosetests --with-coverage --cover-package=service
