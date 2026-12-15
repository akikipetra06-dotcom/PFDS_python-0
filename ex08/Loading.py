def ft_tqdm(lst: range) -> None:
    """Display a progress bar while iterating over lst."""
    total = len(lst)
    bar_len = 64
    for i, item in enumerate(lst, 1):
        percent = int(i * 100 / total)
        filled = int(bar_len * i / total)
        if filled == 0:
            bar = " " * bar_len
        else:
            bar = "=" * (filled - 1) + ">" + " " * (bar_len - filled)
        print(f"\r{percent:3d}%|[{bar}]|{i}/{total}", end="", flush=True)
        yield item
