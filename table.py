def render_table(headers: list[str], rows: list[list[str]]) -> str:
    if not headers:
        raise ValueError("Headers không được để trống")

    column_count = len(headers)
    widths = [len(header) for header in headers]

    for row in rows:
        if len(row) != column_count:
            raise ValueError("Số cột của dòng dữ liệu không khớp với số cột tiêu đề")
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(str(cell)))

    def format_row(cells: list[str]) -> str:
        padded = [str(cell).ljust(widths[index]) for index, cell in enumerate(cells)]
        return "| " + " | ".join(padded) + " |"

    def build_separator() -> str:
        parts = ["-" * (width + 2) for width in widths]
        return "+" + "+".join(parts) + "+"

    lines = [build_separator(), format_row(headers), build_separator()]
    for row in rows:
        lines.append(format_row(row))
    lines.append(build_separator())

    return "\n".join(lines)
