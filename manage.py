#!/usr/bin/env python
import os
import sys

# entry point for django commands
def main():
    # set default settings file
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'qandans.settings')

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Is it installed?"
        ) from exc

    # run django commands
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()