import tempfile
import subprocess
import os
import sys

class Runner:
    def __init__(self, timeout: int = 30):
        self.timeout = timeout

    def run_code(self, code: str) -> dict:
        """
        Creates a temporary directory, sets up a fresh python venv,
        writes the generated agent code, and executes it with a timeout.
        """
        with tempfile.TemporaryDirectory() as tmpdir:
            try:
                # 1. Setup a fresh venv in the temporary directory
                venv_dir = os.path.join(tmpdir, "venv")
                subprocess.run([sys.executable, "-m", "venv", venv_dir], check=True, capture_output=True)

                # Find the path to the newly created venv's python executable
                if sys.platform == "win32":
                    venv_python = os.path.join(venv_dir, "Scripts", "python.exe")
                else:
                    venv_python = os.path.join(venv_dir, "bin", "python")

                # 2. Write the code to a file
                script_path = os.path.join(tmpdir, "generated_agent.py")
                with open(script_path, "w") as f:
                    f.write(code)

                # 3. Execute the code using the venv's python within the timeout limit
                result = subprocess.run(
                    [venv_python, script_path],
                    capture_output=True,
                    text=True,
                    timeout=self.timeout
                )

                if result.returncode == 0:
                    return {"status": "success", "stdout": result.stdout, "stderr": result.stderr}
                else:
                    return {"status": "error", "stdout": result.stdout, "stderr": result.stderr, "exit_code": result.returncode}

            except subprocess.TimeoutExpired as e:
                return {
                    "status": "error",
                    "error": "TimeoutExpired",
                    "message": f"Execution timed out after {self.timeout} seconds.",
                    "stdout": getattr(e, 'stdout', ''),
                    "stderr": getattr(e, 'stderr', '')
                }
            except Exception as e:
                 return {
                    "status": "error",
                    "error": type(e).__name__,
                    "message": str(e)
                }

if __name__ == "__main__":
    # Simple test for the runner
    r = Runner()
    code = """
print("Hello from the sandbox!")
import sys
print(sys.executable)
    """
    print(r.run_code(code))
