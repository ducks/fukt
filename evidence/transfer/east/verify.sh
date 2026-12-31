set -e
export TMPDIR="$PWD/scratch" HOME="$PWD/scratch"
cd "$1"
python3 -W error::ResourceWarning -m unittest discover -s tests -v
python3 -m compileall -q model_fingerprint
