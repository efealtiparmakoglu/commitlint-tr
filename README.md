# commitlint-tr

Check the first line of a commit message with Python 3. The linter accepts an optional scope and a breaking-change marker.

```sh
python3 commitlint_tr.py 'feat(ui): add keyboard shortcuts'
printf '%s\n' 'fix(parser): handle empty input' | python3 commitlint_tr.py
# ✓ OK
```

A message passed as an argument takes precedence over piped input. Without arguments, the program reads a message from the pipe.

The subject has a 72-character limit. The description must start without a capital letter and end without a period. The allowed types are `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore` and `revert`.

The program returns 0 for a valid message, 1 for a rule violation or 2 for missing input. To check the latest commit, run `git log -1 --format=%B | python3 commitlint_tr.py`.

Run `python3 -m unittest discover -s tests` to check the rules.
