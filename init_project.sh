echo "Initializing Poetry.."
POETRY_EXISTS="$(command -v poetry)"

if $POETRY_EXISTS &>/dev/null
then
  poetry init -n
  echo "Poetry initialized in $(pwd)"
  echo "Creating venv.."
  poetry env use python3
  echo "Poetry venv created"
  echo "Adding dependencies.."
  poetry add $(cat deps.txt)
  echo "Added dependencies"
else
  echo "Poetry not found; make sure poetry is installed and installed correctly"
fi
