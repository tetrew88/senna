"""extra import"""
import unittest

"""core imports"""
from classes.utils.processes.externalProcess import *
from tests.commons.testHelpers.testPrograms import *

class Test_externalProcess_s(unittest.TestCase):
    """
        security testing class of the ExternalProcess

            test scenarios:
                locked class
                program never confused
                corrupted payloads
                command never exported
    """

    def setUp(self):
        self.process = ExternalProcess(processPid=start_external_program([*WAITING_COMMAND, "--password=valeur-secrete"]), readOnly=False)
        self.pid = self.process.processPid
        self.addCleanup(ProcessTool.kill_process, self.pid, self.process.processIdentity)

    def test_security_locked_class(self):
        self.process.lock()
        checksum = self.process.checksum

        for method in [self.process.stop, self.process.kill, self.process.suspend, self.process.refresh]:
            assert method() == False

        assert self.process.from_dict(ExternalProcess().to_dict()) == False
        assert self.process.checksum == checksum
        assert ProcessTool.process_exists(self.pid) == True

    def test_security_program_never_confused(self):
        other = ExternalProcess.__init_from_dict__(self.process.to_dict() | {"processIdentity": "identity of another computer"})
        assert other.kill() == False
        assert ProcessTool.process_exists(self.pid) == True

    def test_security_corrupted_payloads(self):
        checksum = self.process.checksum

        for payload in ["", "{invalid_json", "[]", "null"]:
            assert self.process.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b""]:
            assert self.process.from_bytes(payload) == False

        assert self.process.checksum == checksum

    def test_security_command_never_exported(self):
        for exported in (str(self.process), repr(self.process), self.process.to_json()):
            assert "valeur-secrete" not in exported
