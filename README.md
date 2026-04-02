# ✈️ Airport Flight Data Analyser

A Python-based flight data analysis application built as part of 2nd year university IT coursework. The program loads flight departure data from CSV files, performs statistical analysis, saves results, and visualises hourly airline departures as a histogram.

## 📋 Description

This console and graphics application allows users to select a European airport and year, then analyses the corresponding flight data. It validates all user inputs, computes 10 flight statistics, saves results to a text file, and generates a scaled horizontal histogram for any selected airline.

## ✨ Features

- Validates airport codes, years, and airline codes with clear error messages
- Loads and parses structured flight data from CSV files
- Calculates 10 flight statistics including delays, distances, temperatures, and more
- Saves results to `results.txt` without overwriting previous runs
- Generates a horizontal histogram of hourly departures per airline
- Loops to allow analysis of multiple datasets in one session

## 🛠️ Requirements

- Python 3.x
- `graphics.py` (John Zelle's graphics library)

Install if needed:
```bash
