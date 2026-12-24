# To-Do

## Callables commands

1. - [ ] `ovt venv list {{path}}`: Show disk virtual environments availables in the `{{path}}`
2. - [ ] `ovt venv clean`: Remove the selected environments
3. - [ ] `ovt dep list`: Show dependencies unused from CURRENT virtual environment (outside of a venv gives an error)
4. - [ ] `ovt dep clean`: Remove the selected dependencies
5. - [ ] `ovt venv -g cache`: Clear general python cache

## InitVenv implementation:

1. - [ ] `ovt venv i`: Init a virtual environment and activate it automatically (this version with options selector)
    - [ ] **options to select**:
        1. - [ ] `python version`: Get python availables from user system (`default=python_system_version`)
        2. - [ ] `name`: Virtual Environment name (`default=.venv`)
        3. - [ ] `manager`: Environment manager, `uv`, `virtualenv`, `hatch` all available as extra modules (e.g. "ovt[uv]", `default=pip`)
        4. - [ ] `template`: "PyPi Project", "flet app", "Dockerized", "Basic module", and others (templates from github) `default=None`
        5. - [ ] `linter`: Ruff, Flake8, Pylint, MyPy, PyRight, ty (`default=None`)
2. - [ ] `ovt venv i -d`: Init virtual environement with all values as default
3. - [ ] Coming soon more ideas ...