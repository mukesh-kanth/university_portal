def validate_submission(fields, data, files):
    errors = {}

    for field in fields:
        if field.is_required:
            if field.field_type == 'text':
                if not data.get(str(field.id)):
                    errors[field.label] = "This field is required"
            elif field.field_type == 'file':
                if not files.get(str(field.id)):
                    errors[field.label] = "File is required"

    return errors
