import json


def read_template(file_path):
    # Load the local template; this is not a Contentstack API schema.
    with open(file_path, encoding='utf-8') as file:
        template = json.load(file)
    if 'page_name' not in template or 'components' not in template:
        raise ValueError('Invalid page template.')
    for component in template['components']:
        if 'component' not in component or 'fields' not in component:
            raise ValueError('Invalid component definition.')
    return template
