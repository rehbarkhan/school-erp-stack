#!/bin/sh
set -e

echo "Running migrations"
django-admin migrate --settings=erp.settings

echo "Collecting static files"
django-admin collectstatic --noinput --settings=erp.settings

echo "Starting development web server..."

mod_wsgi-express start-server \
  --application-type module erp.wsgi \
  --url-alias /assets ./static_root \
  --reload-on-changes \
  --log-to-terminal \
  --port 8000