
import json
import os

class ConfigManager:
    def __init__(self, config_file=None, defaults=None):
        self._config = {}
        if defaults:
            self._config.update(defaults)
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r') as f:
                self._config.update(json.load(f))
        self._apply_env_overrides()

    def _apply_env_overrides(self):
        for key, value in os.environ.items():
            if key.startswith('APP_CONFIG_'):
                config_path = key[len('APP_CONFIG_'):].lower().replace('__', '.')
                self._set_by_dot_notation(config_path, value)

    def _set_by_dot_notation(self, path, value):
        parts = path.split('.')
        current = self._config
        for i, part in enumerate(parts):
            if i == len(parts) - 1:
                current[part] = value
            else:
                if part not in current or not isinstance(current[part], dict):
                    current[part] = {}
                current = current[part]

    def get(self, path, default=None):
        parts = path.split('.')
        current = self._config
        for part in parts:
            if isinstance(current, dict) and part in current:
                current = current[part]
            else:
                return default
        return current

    def validate(self, required_keys):
        missing = []
        for key_path in required_keys:
            if self.get(key_path) is None:
                missing.append(key_path)
        if missing:
            raise ValueError(f"Missing required configuration keys: {', '.join(missing)}")
        return True

    def __getattr__(self, name):
        return self.get(name)

    def __repr__(self):
        return json.dumps(self._config, indent=2)


if __name__ == '__main__':
    # Example Usage
    print("--- Example 1: Basic Usage ---")
    # Create a dummy config file
    with open('config.json', 'w') as f:
        json.dump({
            "database": {
                "host": "localhost",
                "port": 5432,
                "user": "admin"
            },
            "api_key": "12345"
        }, f, indent=2)

    config = ConfigManager(config_file='config.json')
    print(f"Database Host: {config.get('database.host')}")
    print(f"API Key: {config.api_key}")

    print("\n--- Example 2: Environment Variable Override ---")
    os.environ['APP_CONFIG_DATABASE__PORT'] = '5433'
    os.environ['APP_CONFIG_NEW_SETTING'] = 'env_value'
    config_env = ConfigManager(config_file='config.json')
    print(f"Database Port (from env): {config_env.get('database.port')}")
    print(f"New Setting (from env): {config_env.new_setting}")
    del os.environ['APP_CONFIG_DATABASE__PORT']
    del os.environ['APP_CONFIG_NEW_SETTING']

    print("\n--- Example 3: Defaults and Validation ---")
    defaults = {
        "app": {
            "name": "My App",
            "version": "1.0"
        },
        "logging": {
            "level": "INFO"
        }
    }
    config_defaults = ConfigManager(config_file='config.json', defaults=defaults)
    print(f"App Name: {config_defaults.app.name}")
    print(f"Logging Level: {config_defaults.logging.level}")

    try:
        config_defaults.validate(['database.host', 'api_key', 'app.name', 'non_existent_key'])
    except ValueError as e:
        print(f"Validation Error: {e}")

    # Clean up dummy config file
    os.remove('config.json')
