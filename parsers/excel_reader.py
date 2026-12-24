from openpyxl import load_workbook


def read_excel(file_path):
    # Read cached cell values without changing the workbook.
    workbook = load_workbook(file_path, read_only=True, data_only=True)
    try:
        rows = workbook.active.iter_rows(values_only=True)
        first = next(rows, None)
        if first is None:
            return []
        headers = [str(v).strip().lower() if v is not None else '' for v in first]
        if not {'component', 'field', 'value'}.issubset(headers):
            raise ValueError('Excel must contain component, field and value columns.')
        return [dict(zip(headers, row)) for row in rows if any(v is not None for v in row)]
    finally:
        workbook.close()
