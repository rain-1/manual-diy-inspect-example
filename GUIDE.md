# Getting started with using Inspect to make a simple eval

## Setting up the python environment

* Create a virtual environment with uv: `uv venv`
* Activate it `source .venv/bin/activate`
* Install inspect `uv pip install inspect-ai`
* Install openai `uv pip install openai`

## Run the eval

* Set up .env to have an OpenRouter key: `export OPENROUTER_API_KEY=none`
* `source .env`
* `inspect eval diyeval.py --model openrouter/openai/gpt-oss-20b:free`

## View the results

* `uv run inspect view`
