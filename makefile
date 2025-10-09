run_tests:
	echo "before tests"
	source $$HOME/miniconda/bin/activate; \
	conda activate skillbox_2; \
	pytest; \
	conda diactivate; \
	echo "after tests"

