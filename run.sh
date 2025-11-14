#!/bin/bash
export METRO_API_KEY="YOUR_API_KEY_HERE"
uvicorn backend.main:app --reload --port 8000
