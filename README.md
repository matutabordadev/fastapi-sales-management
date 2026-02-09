# Sales Backend

Python backend project designed to demonstrate clean architecture principles, business-driven design, automated testing, and SQLite persistence.

This repository focuses on backend fundamentals and code quality rather than framework-heavy implementations.

---

## Project Goals

- Apply clean architecture principles
- Separate business logic from infrastructure concerns
- Build a testable and maintainable backend
- Demonstrate repository pattern and persistence abstraction
- Provide a solid foundation for a future API layer

---

## Architecture Overview

The project follows a layered architecture, where each layer has a clear responsibility:

- Domain (Models)  
  Core business entities and rules.  
  Free of framework and infrastructure dependencies.

- Application (Services)  
  Orchestrates use cases and business workflows.

- Infrastructure (Repositories)  
  Handles data persistence (in-memory and SQLite implementations).

- Controllers  
  Entry point for user interaction (CLI-based at this stage).

This design allows replacing infrastructure components (for example, persistence or API layer) without modifying business logic.

---

## Project Structure

```
app/
  controllers/
  services/
  repositories/
    sale_repository.py
    sqlite_sale_repository.py
  models/
  exceptions/
tests/
main.py
README.md
.gitignore
```

---

## Features

- Clean architecture with clear separation of concerns
- Domain-driven validation and business rules
- Repository pattern with interchangeable implementations
- SQLite persistence
- Pytest test suite covering domain, services, and repositories
- Designed for easy extension with a REST API layer

---

## Running the Project

Run the CLI example from the project root:

```bash
python main.py
```

This will:
- Create a SQLite database file (sales.db) if it does not exist
- Persist valid sales
- Reject invalid input based on domain rules

---

## Testing

The project includes automated tests covering:
- Domain validations
- Service orchestration
- SQLite repository behavior

Run the full test suite with:

```bash
pytest
```

All tests should pass before committing changes.

---

## Persistence

- SQLite is used as the persistence layer
- The database file is created automatically at runtime
- The database file (sales.db) is excluded from version control via .gitignore

Thanks to the repository abstraction, the persistence mechanism can be replaced without modifying business logic.

---

## Roadmap

Planned next steps include:
- REST API implementation using FastAPI
- Proper HTTP error handling
- API-level automated tests
- Deployment-ready configuration

---

## Notes

This project intentionally avoids heavy frameworks in order to focus on:
- backend architecture fundamentals
- clean separation of responsibilities
- maintainable and testable Python code

The current implementation serves as a solid foundation for future extensions.

---

## Author

Backend project developed as part of professional backend training and portfolio development.