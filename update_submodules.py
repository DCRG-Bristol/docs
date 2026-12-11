import subprocess
import sys

def run(cmd, cwd=None):
    """Run a command and return (success, output)."""
    try:
        result = subprocess.run(cmd, cwd=cwd, text=True, shell=False,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        return result.returncode == 0, result.stdout.strip()
    except Exception as e:
        return False, str(e)

def get_submodules():
    """Return a list of submodule paths from .gitmodules."""
    success, output = run(["git", "config", "--file", ".gitmodules", "--get-regexp", "path"])
    if not success:
        print("Error reading .gitmodules")
        sys.exit(1)
    return [line.split()[1] for line in output.splitlines()]

def default_branch(path):
    """Return the name of the branch origin's HEAD points at (e.g. master or main), or None."""
    run(["git", "remote", "set-head", "origin", "--auto"], cwd=path)
    success, output = run(["git", "symbolic-ref", "--short", "refs/remotes/origin/HEAD"], cwd=path)
    if success and output.startswith("origin/"):
        return output[len("origin/"):]
    return None

def update_submodule(path, branch=None):
    """Move a submodule to the latest commit of a branch (default: the repository's default branch)."""
    print(f"\nUpdating submodule: {path}")
    if branch is None:
        branch = default_branch(path)
        if branch is None:
            print("Could not work out the default branch... FAILED")
            return False
        print(f"Default branch is '{branch}'")
    steps = [
        (["git", "fetch", "origin", branch], "Fetching"),
        (["git", "checkout", branch], "Checking out branch"),
        (["git", "merge", "--ff-only", f"origin/{branch}"], "Fast-forwarding to origin branch"),
    ]
    for cmd, desc in steps:
        success, output = run(cmd, cwd=path)
        print(f"{desc}... {'OK' if success else 'FAILED'}")
        if not success:
            print(output)
            return False
    return True

def main():
    # optional argument: use this branch for every submodule, otherwise each one's default branch
    branch = sys.argv[1] if len(sys.argv) > 1 else None
    if branch:
        print(f"Updating all submodules to latest on branch '{branch}'")
    else:
        print("Updating all submodules to latest on their default branch")

    failed = []
    for path in get_submodules():
        if update_submodule(path, branch):
            run(["git", "add", path])
        else:
            failed.append(path)

    print("\nDone.")
    if failed:
        print("Failed to update: " + ", ".join(failed))
    print("Now commit and push the changes in the parent repo:")
    print("  git commit -m \"Update submodules\"")
    print("  git push")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
