"""extra import"""
import tempfile
import time
import unittest
from pathlib import Path

"""core imports"""
from classes.tools.processTools.processTool import *
from tests.commons.testHelpers.testPrograms import *

class Test_processTool_f(unittest.TestCase):
    """
        functional testing class of the ProcessTool

            test scenarios:
                serialization_pipeline
                complete life of a program
                program which saves its work when it is asked to stop
                program which refuses to stop
                program started in its folder, with special characters
                programs of another senna program
    """

    def wait_file(self, filePath: Path):
        """
            method used for wait until a program writes a file
        """
        endTime = time.monotonic() + 30

        while filePath.exists() == False and time.monotonic() < endTime:
            time.sleep(0.05)

        assert filePath.exists() == True

    def test_scenario_serialization_pipeline(self):
        source = ProcessTool(id=5, toolName="exported tool", toolConfig={"option": 1}, readOnly=False)
        received = ProcessTool.__init_from_bytes__(source.to_bytes())
        assert received == source
        assert received.checksum == source.checksum

        target = ProcessTool(readOnly=False)
        assert target.from_json(source.to_json()) == True
        assert target == source

        clone = source.clone(readOnly=False)
        assert clone.uuid != source.uuid
        assert "toolName: exported tool" in str(clone)

    def test_scenario_complete_life_of_a_program(self):
        pid = ProcessTool.start_process(WAITING_COMMAND)
        identity = ProcessTool.get_process_identity(pid)

        try:
            assert pid in ProcessTool.find_processes_by_name(ProcessTool.get_process_name(pid))
            assert ProcessTool.suspend_process(pid, identity) == True
            assert ProcessTool.resume_process(pid, identity) == True

            newPid = ProcessTool.restart_process(pid, identity, forceStop=True)
            assert ProcessTool.process_exists(pid, identity) == False
            assert ProcessTool.process_exists(newPid) == True

            newIdentity = ProcessTool.get_process_identity(newPid)
            assert newIdentity != identity
            assert ProcessTool.stop_process(newPid, newIdentity, forceStop=True) == True
            assert ProcessTool.wait_process(newPid, newIdentity, 0) == True
            assert ProcessTool.get_process_exit_code(newPid, newIdentity) != 0
        finally:
            ProcessTool.kill_process(pid, identity)

    @unittest.skipIf(platform.system() == "Windows", "on Windows, only a program with a window can be asked to stop")
    def test_scenario_program_saves_its_work(self):
        with tempfile.TemporaryDirectory() as directory:
            code = (
                "import pathlib, signal, sys, time\n"
                "def save(*informations):\n"
                "    pathlib.Path('saved.txt').write_text('ok')\n"
                "    sys.exit(0)\n"
                "signal.signal(signal.SIGTERM, save)\n"
                "pathlib.Path('ready.txt').write_text('ok')\n"
                "time.sleep(60)\n"
            )
            pid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", code], directory)

            try:
                self.wait_file(Path(directory) / "ready.txt")

                # even a suspended program receives the request
                assert ProcessTool.suspend_process(pid) == True
                assert ProcessTool.stop_process(pid) == True
                assert (Path(directory) / "saved.txt").read_text() == "ok"
                assert ProcessTool.get_process_exit_code(pid) == 0
            finally:
                ProcessTool.kill_process(pid)

    @unittest.skipIf(platform.system() == "Windows", "signal.SIGTERM can not be ignored on Windows")
    def test_scenario_program_refuses_to_stop(self):
        with tempfile.TemporaryDirectory() as directory:
            code = "import pathlib, signal, time; signal.signal(signal.SIGTERM, signal.SIG_IGN); pathlib.Path('ready.txt').write_text('ok'); time.sleep(60)"
            pid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", code], directory)

            try:
                self.wait_file(Path(directory) / "ready.txt")
                assert ProcessTool.stop_process(pid, timeout=0.3) == False
                assert ProcessTool.process_exists(pid) == True
                assert ProcessTool.stop_process(pid, timeout=0.3, forceStop=True) == True
            finally:
                ProcessTool.kill_process(pid)

    def test_scenario_program_in_its_folder(self):
        with tempfile.TemporaryDirectory() as directory:
            workingDirectory = Path(directory) / "données été"
            workingDirectory.mkdir()
            (workingDirectory / "main.py").write_text("import pathlib, sys; pathlib.Path('result.txt').write_text(sys.argv[1], encoding='utf-8')", encoding="utf-8")

            pid = ProcessTool.start_process([ProcessTool.get_python_path(), "main.py", "un argument, été"], str(workingDirectory))
            assert ProcessTool.wait_process(pid, timeout=30) == True
            assert ProcessTool.get_process_exit_code(pid) == 0
            assert (workingDirectory / "result.txt").read_text(encoding="utf-8") == "un argument, été"

    def test_scenario_programs_of_another_senna_program(self):
        # homeAutomationServer starts a program with the ProcessTool, then it ends: this program must still be recognized
        with tempfile.TemporaryDirectory() as directory:
            waitingCode = "import time; time.sleep(60)"
            childCode = f"import pathlib, subprocess, sys, time; child = subprocess.Popen([sys.executable, '-c', '{waitingCode}']); pathlib.Path('child.tmp').write_text(str(child.pid)); pathlib.Path('child.tmp').rename('child.txt'); time.sleep(60)"
            serverCode = (
                "import pathlib, sys\n"
                "sys.path.insert(0, sys.argv[1])\n"
                "from classes.tools.processTools.processTool import ProcessTool\n"
                "ProcessTool.set_senna_program_name('homeAutomationServer')\n"
                "pid = ProcessTool.start_process([ProcessTool.get_python_path(), '-c', sys.argv[2]])\n"
                "pathlib.Path('program.txt').write_text(str(pid))\n"
            )
            sennaDirectory = str(Path(__file__).resolve().parents[5])
            serverPid = ProcessTool.start_process([ProcessTool.get_python_path(), "-c", serverCode, sennaDirectory, childCode], directory)
            assert ProcessTool.wait_process(serverPid, timeout=30) == True
            assert ProcessTool.get_process_exit_code(serverPid) == 0

            pid = int((Path(directory) / "program.txt").read_text())
            pids = [pid]

            try:
                self.wait_file(Path(directory) / "child.txt")
                childPid = int((Path(directory) / "child.txt").read_text())
                pids.append(childPid)

                for startedPid in pids:
                    assert ProcessTool.is_senna_process(startedPid) == True
                    assert ProcessTool.get_senna_process_starter(startedPid) == "homeAutomationServer"

                # the program was started by senna, its child was started by the program
                assert ProcessTool.is_senna_process_child(childPid) == True

                if ProcessTool.get_process_parent(childPid) == pid:
                    assert ProcessTool.is_senna_process_child(pid) == False

                sennaPids = ProcessTool.find_senna_processes()
                externalPids = ProcessTool.find_external_processes()
                assert set(pids) <= set(sennaPids)
                assert set(sennaPids) & set(externalPids) == set()
            finally:
                for startedPid in reversed(pids):
                    ProcessTool.kill_process(startedPid)
