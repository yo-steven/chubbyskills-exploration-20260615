# chubbyskills-exploration-20260615

This repo is a learning experiment by Steven Li based on [chubbyguan/chubbyskills](https://github.com/chubbyguan/chubbyskills).

It is not affiliated with the original project. It records one day's experiment with the codebase.

## What's different from upstream

- Added `wechat-article-ingest/tests/test_extract.py` – 7 unit tests for pure functions `clean_text` and `extract_metadata` in `extract.py`. Uses only stdlib and pytest; no model dependencies.
- Added `.github/workflows/test.yml` – a CI workflow that runs `pytest wechat-article-ingest/tests/ -v` on push to main and on pull requests.
- File count: 2 files added. Rough LOC delta: +50 lines.
- The tests pass (verified by the test report). Installation of the main project was not required since tests only need pytest.

## Status

This repo is not maintained. Issues filed here will not be addressed. If you want the maintained version of the project, use [the upstream repo](https://github.com/chubbyguan/chubbyskills).

If something here is useful, port it upstream yourself or open an issue on the upstream repo with a link to this work.

The original project workflow files are stored in `UPSTREAM_WORKFLOWS_DISABLED/` for reference. They are not active in this snapshot.

## License

The original LICENSE file is preserved verbatim in this repository.

## Upstream attribution

Original project: chubbyguan/chubbyskills
Upstream commit at fork time: 09d46fdc94ff7f47be3a28f307f408ae39a9b40a
