"""
    commands of the small programs started by the tests: the python which executes the tests exists on all the systems

        WAITING_COMMAND: program which does nothing during one minute, the tests stop it before
        FAILING_COMMAND: program which ends immediately with the exit code 3

    start_external_program: start a program without the ProcessTool, like the system or the user does: it has no mark of senna
"""

"""extra import"""
import os
import subprocess

"""core imports"""
from globalValues import SENNA_PROCESS_MARK
from classes.tools.processTools.processTool import ProcessTool

WAITING_COMMAND = [ProcessTool.get_python_path(), "-c", "import time; time.sleep(60)"]
FAILING_COMMAND = [ProcessTool.get_python_path(), "-c", "raise SystemExit(3)"]

# the programs are kept: python warns when a program in progress is forgotten
EXTERNAL_PROGRAMS = []

def start_external_program(command: list = WAITING_COMMAND):
    """
        method used for start a program without the ProcessTool, the test must kill it

            return:
                int (number of the process)
    """
    environment = {name: value for name, value in os.environ.items() if name != SENNA_PROCESS_MARK}
    program = subprocess.Popen(command, env=environment, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    EXTERNAL_PROGRAMS.append(program)

    return program.pid
