"""extra import"""
import json
import unittest

"""core imports"""
from classes.utils.processes.sennaProcess import *
from tests.commons.testHelpers.testPrograms import *

class Test_sennaProcess_s(unittest.TestCase):
    """
        security testing class of the SennaProcess

            test scenarios:
                locked class
                starter tampering
                corrupted payloads
                command and environment never exported
    """

    def setUp(self):
        self.process = SennaProcess(processCommand=[*WAITING_COMMAND, "--password=valeur-secrete"], readOnly=False)
        assert self.process.start() == True
        self.addCleanup(ProcessTool.kill_process, self.process.processPid, self.process.processIdentity)

    def test_security_locked_class(self):
        self.process.lock()
        checksum = self.process.checksum

        for method in [self.process.start, self.process.stop, self.process.kill, self.process.restart, self.process.refresh]:
            assert method() == False

        assert self.process.from_dict(SennaProcess().to_dict()) == False
        assert self.process.update({"sennaProcessStarterName": "forged", "readOnly": False}) == False
        assert self.process.checksum == checksum

    def test_security_starter_tampering(self):
        for name, value in [("sennaProcessStarterName", "forged"), ("sennaProcessIsChild", True)]:
            with self.assertRaises(PermissionError):
                setattr(self.process, name, value)
            assert self.process.update({name: value}) == False

        exported = self.process.to_dict()
        rebuilt = SennaProcess(readOnly=False)
        assert rebuilt.from_dict(exported | {"sennaProcessStarterName": "forged"}) == True
        assert rebuilt.checksum != exported["checksum"]

    def test_security_corrupted_payloads(self):
        checksum = self.process.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345"]:
            assert self.process.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b""]:
            assert self.process.from_bytes(payload) == False

        # a line break could write a false line in the logs
        for badName in ["server\n[INFO] false line", "\x1b[2J", "a" * 1000, None]:
            assert self.process.from_json(json.dumps(self.process.to_dict() | {"sennaProcessStarterName": badName})) == False

        assert self.process.checksum == checksum

    def test_security_command_and_environment_never_exported(self):
        mark = ProcessTool.get_senna_process_mark(self.process.processPid)
        assert mark != ""

        for exported in (str(self.process), repr(self.process), self.process.to_json(), self.process.to_bytes().decode(BYTES_ENCODING), str(self.process.diff(SennaProcess()))):
            assert "valeur-secrete" not in exported
            assert SENNA_PROCESS_MARK not in exported
            assert mark not in exported
