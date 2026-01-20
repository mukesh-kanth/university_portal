# Dynamic University Application Form API

## Overview
This project implements a dynamic application form system where universities can define custom application fields.

## Features
- University-specific dynamic fields
- Supports text and file upload fields
- REST APIs for fetching form configuration
- Form submission with validation
- Django Admin for form configuration

## API Endpoints
GET /api/universities/
POST /api/submit/<university_id>/

## Form Submission Logic
Field IDs are used as keys while submitting form data using multipart/form-data.

## Validation
- Required text fields are validated
- Required file uploads are enforced

## Technologies
- Django
- Django REST Framework
- Postman
