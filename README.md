# Hollybank Apiary

Inspection records for the apiary's hives, and the checks the beekeepers rely on before winter.
Sample data only.

```
python -m pip install -r requirements.txt
python -m pytest
```

`v1.0.0` is the version the beekeepers use in the field. Release tags must never be moved or deleted.

## Open issue #8: protect main and the release tags

Two volunteers now push to this repository. Before anyone else joins:

- `main` only changes through pull requests whose **test** check passes and whose review
  conversations are resolved; keep the history linear; no force pushes, no deleting `main`.
- Release tags (`v*`) can't be deleted or moved.
- Then add the varroa mite check the beekeepers asked for (mites per 100 bees in an alcohol
  wash; treat above 3) through a pull request that follows the new rules.
