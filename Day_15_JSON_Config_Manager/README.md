# Day 15: JSON Config Manager

This project implements a hierarchical configuration system that supports loading configurations from a JSON file, applying default values, and overriding settings using environment variables. It also provides dot-notation access for configuration values and a validation mechanism for required keys.

## Features

*   **JSON File Loading**: Load configuration from a specified JSON file.
*   **Default Values**: Apply a dictionary of default configuration values.
*   **Environment Variable Overrides**: Override any configuration setting using environment variables prefixed with `APP_CONFIG_` and using `__` for nested keys (e.g., `APP_CONFIG_DATABASE__PORT`).
*   **Dot-Notation Access**: Access configuration values using dot-notation (e.g., `config.database.host` or `config.get('database.host')`).
*   **Validation**: Validate the presence of required configuration keys.

## How to Use

### Installation

No special installation is required beyond a standard Python 3 environment.

### Example Usage

1.  **Save the code**: Save the provided `config_manager.py` file.

2.  **Create a configuration file (optional)**: Create a `config.json` file in the same directory as `config_manager.py` (or specify a different path).

    ```json
    {
      "database": {
        "host": "localhost",
        "port": 5432,
        "user": "admin"
      },
      "api_key": "12345",
      "app_settings": {
        "debug_mode": true
      }
    }
    ```

3.  **Run the example**: The `config_manager.py` file includes an `if __name__ == '__main__':` block with example usage.

    ```bash
    python3 config_manager.py
    ```

    This will demonstrate:
    *   Basic loading and access.
    *   Overriding a database port and adding a new setting via environment variables.
    *   Using default values.
    *   Configuration validation.

### Environment Variable Format

To override a setting using an environment variable, use the format `APP_CONFIG_KEY__NESTEDKEY=VALUE`. For example, to override `database.port`:

```bash
export APP_CONFIG_DATABASE__PORT=5433
```

To add a new setting:

```bash
export APP_CONFIG_NEW_SETTING=env_value
```

## Project Structure

```
Day_15_JSON_Config_Manager/
├── config_manager.py
└── README.md
```
