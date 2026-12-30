"""extra import"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.tools.processTools.processTool import *
from tests.commons.testHelpers.testPrograms import *

class Test_processTool_s(unittest.TestCase):
    """
        security testing class of the ProcessTool

            test scenarios:
                1. Read-only bypass attempts on ProcessTool instance
                2. Malicious & malformed payloads injection
                3. senna and the operating system never stopped nor suspended
                4. Number given to another program: the new program is never touched
                5. Hidden commands in the arguments never executed
                6. Scripts of Windows and false programs of the current folder refused
                7. Program of another user never started again with the rights of senna
                8. Command (it can contain a password) never in the informations
                9. False marks of senna in the environment of a program
                10. Environment of a program (it can contain passwords) never kept
    """

    def test_security_readonly_bypass_attempts(self):
        lockedTool = ProcessTool(toolConfig={"safeMode": True})
        checksum = lockedTool.checksum

        for attrName, value in [("toolName", "forged"), ("toolConfig", {}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, attrName, value)

        maliciousDict = ProcessTool(readOnly=False).to_dict()
        assert lockedTool.update({"toolName": "forged", "readOnly": False}) == False
        assert lockedTool.from_dict(maliciousDict) == False
        assert lockedTool.from_json(json.dumps(maliciousDict)) == False
        assert lockedTool.checksum == checksum

    def test_security_corrupted_payloads(self):
        tool = ProcessTool(readOnly=False)
        checksum = tool.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert tool.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert tool.from_bytes(payload) == False

        assert tool.checksum == checksum

    def test_security_protected_programs(self):
        currentPid = ProcessTool.get_current_process_pid()

        # psutil.Process is replaced: if the protection fails, the tests are not stopped
        with (mock.patch.object(psutil.Process, "kill") as kill,
              mock.patch.object(psutil.Process, "terminate") as terminate,
              mock.patch.object(psutil.Process, "suspend") as suspend,
              mock.patch.object(ProcessTool, "ask_process_to_stop") as askToStop):
            for pid in [currentPid, *ProcessTool.get_processes()[:2]]:
                assert ProcessTool.is_process_protected(pid) == True, pid
                assert ProcessTool.stop_process(pid, forceStop=True) == False
                assert ProcessTool.kill_process(pid) == False
                assert ProcessTool.suspend_process(pid) == False
                assert ProcessTool.restart_process(pid, forceStop=True) == -1

            for method in [kill, terminate, suspend, askToStop]:
                assert method.called == False

    def test_security_number_given_to_another_program(self):
        pid = ProcessTool.start_process(WAITING_COMMAND)
        identity = ProcessTool.get_process_identity(pid)
        oldIdentity = "identity of the ended program"

        try:
            assert ProcessTool.process_exists(pid, oldIdentity) == False
            assert ProcessTool.stop_process(pid, oldIdentity, forceStop=True) == False
            assert ProcessTool.kill_process(pid, oldIdentity) == False
            assert ProcessTool.suspend_process(pid, oldIdentity) == False
            assert ProcessTool.resume_process(pid, oldIdentity) == False
            assert ProcessTool.restart_process(pid, oldIdentity, forceStop=True) == -1
            assert ProcessTool.wait_process(pid, oldIdentity, 0) == True
            assert ProcessTool.process_exists(pid, identity) == True
        finally:
            assert ProcessTool.kill_process(pid, identity) == True

    def test_security_hidden_commands(self):
        with tempfile.TemporaryDirectory() as directory:
            code = "import pathlib, sys; pathlib.Path('arguments.txt').write_text(chr(10).join(sys.argv[1:]))"
            arguments = ["; echo hacked > hacked.txt", "& echo hacked > hacked.txt", "$(echo hacked > hacked.txt)", "| more", '" & echo hacked > hacked.txt', "%PATH%"]
            pid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", code, *arguments], directory)

            assert ProcessTool.wait_process(pid, timeout=30) == True
            assert (Path(directory) / "arguments.txt").read_text().split("\n") == arguments
            assert (Path(directory) / "hacked.txt").exists() == False

        assert ProcessTool.start_process("echo hacked") == -1
        assert ProcessTool.start_process(["echo hacked; echo again"]) == -1

    def test_security_windows_scripts_and_false_programs(self):
        with mock.patch.object(subprocess, "Popen") as popen:
            with (mock.patch.object(platform, "system", return_value="Windows"), mock.patch.object(ProcessTool, "find_program", return_value="C:\\tools\\start.bat")):
                assert ProcessTool.start_process(["start.bat", '"&calc.exe']) == -1

            with mock.patch.object(shutil, "which", return_value=".\\python.exe"):
                assert ProcessTool.start_process(["python", "main.py"]) == -1

            assert popen.called == False

    def test_security_program_of_another_user(self):
        pid = ProcessTool.start_process(WAITING_COMMAND)

        try:
            realGetUser = ProcessTool.get_process_user
            for otherUser in ["other user", ""]:
                with mock.patch.object(ProcessTool, "get_process_user", side_effect=lambda processPid, processIdentity="": otherUser if processPid == pid else realGetUser(processPid)):
                    assert ProcessTool.restart_process(pid, forceStop=True) == -1

            assert ProcessTool.process_exists(pid) == True
        finally:
            assert ProcessTool.kill_process(pid) == True

    def test_security_command_never_in_informations(self):
        pid = ProcessTool.start_process([*WAITING_COMMAND, "--password=valeur-secrete"])

        try:
            assert "--password=valeur-secrete" in ProcessTool.get_process_command(pid)
            assert "valeur-secrete" not in str(ProcessTool.get_process_informations(pid))
        finally:
            assert ProcessTool.kill_process(pid) == True

    def test_security_false_marks(self):
        # a program can write anything in its environment: a bad name is refused, and a mark never gives a protection
        for falseMark, isSennaProcess in [("text:server%0A[INFO] false line", False), ("%1B[2J", False), ("text:forged", True)]:
            with mock.patch.dict(os.environ, {"SENNA_PROCESS_MARK": falseMark}):
                program = subprocess.Popen(WAITING_COMMAND)

            try:
                assert ProcessTool.is_senna_process(program.pid) == isSennaProcess, falseMark
                assert ProcessTool.is_process_protected(program.pid) == False
            finally:
                program.kill()
                program.wait()

    def test_security_environment_never_in_memory(self):
        with mock.patch.dict(os.environ, {"HOME_PASSWORD": "valeur-secrete"}):
            pid = ProcessTool.start_process(WAITING_COMMAND)

        try:
            with mock.patch.object(ProcessTool, "startedProcesses", {}):
                assert "valeur-secrete" not in ProcessTool.get_senna_process_mark(pid)
            assert "valeur-secrete" not in str(ProcessTool.startedProcesses[pid])
            assert "valeur-secrete" not in str(ProcessTool.get_process_informations(pid))
        finally:
            assert ProcessTool.kill_process(pid) == True
