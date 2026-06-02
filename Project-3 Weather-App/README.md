# Project 3: Weather App

## Overview

The Weather App is a Python-based application that provides real-time weather information for a user-specified city using the OpenWeatherMap API.

The application fetches live weather data from the internet and displays important weather details in a clean and user-friendly format.

---

## Objectives

* Fetch real-time weather information using an API.
* Allow users to search weather conditions for any city.
* Display weather information in an organized format.
* Improve understanding of API integration and JSON data handling.

---

## Features

### User Input

* Accepts city names from users.
* Supports weather searches for cities worldwide.

### Live Weather Data

The application retrieves:

* City Name
* Country
* Temperature (°C)
* Feels Like Temperature
* Humidity (%)
* Atmospheric Pressure (hPa)
* Weather Condition
* Wind Speed (m/s)

### Weather Recommendations

Provides weather-based suggestions such as:

* Stay hydrated during hot weather.
* Wear light clothing in warm conditions.
* Carry a jacket in cool weather.

### Error Handling

* Detects invalid city names.
* Handles API request failures gracefully.
* Displays user-friendly error messages.

---

## Technologies Used

* Python
* Requests Library
* OpenWeatherMap API

---

## API Used

OpenWeatherMap API

Used for retrieving real-time weather information and environmental data.

---

## Project Workflow

1. User enters a city name.
2. Application sends a request to OpenWeatherMap API.
3. API returns weather data in JSON format.
4. Python processes the JSON response.
5. Weather information is displayed to the user.
6. Weather advice is generated based on current conditions.

---

## Skills Learned

* API Integration
* JSON Data Handling
* Error Handling
* User Input Validation
* Python Programming
* Working with External Services

---

## Sample Output

Weather Report

City: Hyderabad

Country: IN

Temperature: 36.2 °C

Humidity: 32%

Weather Condition: Scattered Clouds

Wind Speed: 4.12 m/s

Weather Advice:

* Very hot weather. Stay hydrated.

---

## Future Enhancements

* 5-Day Weather Forecast
* Graphical User Interface (GUI)
* Weather Icons
* GPS-Based Location Detection
* Multiple Unit Support (Celsius/Fahrenheit)

---

## Author

Bhavya Maradapudi

Project developed as part of the Oasis Infobyte Python Programming Internship.
