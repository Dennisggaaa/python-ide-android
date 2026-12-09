# This is the runner module that manages script execution.
import sys
import subprocess

class Runner:
    def run_script(self, script_path):
        try:
            process = subprocess.Popen(['python', script_path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = process.communicate()
            return stdout, stderr
        except Exception as e:
            print(f'Error running script: {e}')