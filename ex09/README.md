# ft_package

A sample Python utility package built for the **42 Python - 0 - Starting** curriculum (`ex09`).

## Included Functions

* `count_in_list(lst, item)`: Count how many times `item` appears in `lst`.
* `ft_filter(function, iterable)`: Replicate Python's built-in `filter()` as an iterator.
* `filterstring(text, nb)`: Return words in `text` whose length is strictly greater than `nb`.
* `ft_tqdm(lst)`: Generator-based terminal progress bar replicating `tqdm`.
* `ft_morse(text)`: Encode alphanumeric text and spaces into Morse code.

## Build & Installation

From inside `ex09/`, build the `.whl` and `.tar.gz` archives and install via `pip`:

```bash
python3 -m build
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

Alternatively, install directly from the source tarball:

```bash
pip install ./dist/ft_package-0.0.1.tar.gz
```

## Verification

```bash
pip show -v ft_package
python3 -c "from ft_package import count_in_list; print(count_in_list(['toto', 'tata', 'toto'], 'toto'))"
```

## Usage

```python
from time import sleep
from ft_package import (
    count_in_list,
    filterstring,
    ft_filter,
    ft_morse,
    ft_tqdm,
)

print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
print(filterstring("Hello the World", 4))               # ['Hello', 'World']
print(list(ft_filter(lambda x: x > 2, [1, 2, 3, 4])))   # [3, 4]
print(ft_morse("SOS"))                                  # ... --- ...

for _ in ft_tqdm(range(50)):
    sleep(0.01)
print()
```

## License

Licensed under the MIT License. See [LICENSE](LICENSE) for details.