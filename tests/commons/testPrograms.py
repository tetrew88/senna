"""
    commands of the small programs started by the tests: the python which executes the tests exists on all the systems

        WAITING_COMMAND: program which does nothing during one minute, the tests stop it before
        FAILING_COMMAND: program which ends immediately with the exit code 3
"""

"""core imports"""
from classes.tools.processTools.processTool import ProcessTool

WAITING_COMMAND = [ProcessTool.get_python_path(), "-c", "import time; time.sleep(60)"]
FAILING_COMMAND = [ProcessTool.get_python_path(), "-c", "raise SystemExit(3)"]
