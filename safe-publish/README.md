# Safe publish

Updates a folder of web pages in one step, with rollback.

```bash
python3 publish.py stage ./site ./live     # check the files and keep a sealed copy
python3 publish.py go    ./live <release>  # make that copy live
python3 publish.py back  ./live            # return to the previous release
```

## How it works

1. **Stage** checks for missing pages, broken links, empty files and possible secret keys, and then saves a copy named after the hash of its contents.
2. **Go** updates a small pointer file in a single operation. It then reads the live files, and restores the previous release if they do not match.
3. If someone else has published since the copy was staged, **go** stops so that their work is not overwritten.

## Tests

The tests cover a damaged release, an outdated release, a broken link and an exposed token.
