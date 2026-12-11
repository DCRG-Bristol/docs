# DCRG Documentation Build
Build project to create DCRG documentation, which is hoted at

https://dcrgdocs.readthedocs.io/en/latest/

# Updating the documentation links
To update the pacakge links, the latest commits have to be set in the submodules. This is done automatically by the `Update submodules` GitHub Action, which runs every Monday and can be started from the Actions tab. It moves each submodule to the latest commit on its default branch and pushes to `master`, which triggers a build on readthedocs. A package can also trigger it straight away by sending a `package-updated` repository dispatch event.

To do it by hand, run the script `update_submodules.py` (optionally with a branch name to use for every submodule) and commit and push the result.

# Active development

run `python update_submodules.py` to update to the latest commits on each submodule

run `pip install -r requirments.txt` to install dependencies

run `sphinx-autobuild source build/html` to host a local, auto-updating, set of the docs

push changes to the master branch to trigger a build of the readthedocs domain.