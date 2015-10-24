# -*- coding: utf-8 -*-
"""
WSGI config for {{cookiecutter.project_name}} project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/1.7/howto/deployment/wsgi/
"""

import utils.transport
import utils.session
import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "{{cookiecutter.repo_name}}.settings.local")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
