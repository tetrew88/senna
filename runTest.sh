coverage run -m pytest -vs --disable-warnings

coverage report -m

coverage html -d 'coverageReport/htmlReport'
coverage json -o 'coverageReport/jsonRapport.json'

echo "fichiers de rapports écrit dans coverageReport"

read