auto-pytest . -o ./tests-auto -v
pytest ./tests-auto --maxfail=1 --disable-warnings -q