# Safe publish

Updates a folder of web pages without ever showing visitors a half-finished site.

```bash
python3 publish.py stage ./site ./live     # check the files and keep a sealed copy
python3 publish.py go    ./live <release>  # make that copy live
python3 publish.py back  ./live            # return to the previous release
```

**What happens**

1. **Stage** checks for missing pages, broken links, empty files and anything that looks like a secret key. Then it seals a copy named after the hash of its contents.
2. **Go** changes one small pointer file in a single step. It reads the live files back, and if they do not match the seal, the old release returns.
3. If someone else published after you staged, **go** refuses, so your older copy cannot overwrite their work.

**Tests.** A damaged release, a stale release, a broken link and a leaked token are each refused.
