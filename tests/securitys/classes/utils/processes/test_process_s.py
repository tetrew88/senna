"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.process import *
from tests.commons.testHelpers.testPrograms import *

class Test_process_s(unittest.TestCase):
    """
        security testing class of the Process

            test scenarios:
                1. Read-only bypass attempts (setters, manipulation methods, update, deserialization)
                2. Protected informations tampering
                3. Malicious & malformed payloads injection
                4. Program of another computer, or number given to another program: never touched
                5. Command (it can contain a password) never exported
                6. Checksum integrity & tampering detection
    """

    def setUp(self):
        self.process = Process(processCommand=[*WAITING_COMMAND, "--password=valeur-secrete"], readOnly=False)
        assert self.process.start() == True
        self.pid = self.process.processPid
        self.addCleanup(ProcessTool.kill_process, self.pid, self.process.processIdentity)

    def test_security_readonly_bypass_attempts(self):
        self.process.lock()
        checksum = self.process.checksum

        for attrName, value in [("processPid", 1), ("processCommand", ["forged"]), ("processDirectory", "forged"), ("includeProcessorUsage", True), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.process, attrName, value)

        for method in [self.process.start, self.process.stop, self.process.kill, self.process.restart, self.process.suspend, self.process.resume, self.process.wait, self.process.refresh]:
            assert method() == False

        maliciousDict = Process(readOnly=False).to_dict()
        assert self.process.update({"processPid": 1, "readOnly": False}) == False
        assert self.process.from_dict(maliciousDict) == False
        assert self.process.from_json(json.dumps(maliciousDict)) == False

        # the copy given can be modified without effect
        self.process.processCommand.append("forged")
        self.process.processChildrenPids.append(666)
        assert "forged" not in self.process.processCommand
        assert self.process.checksum == checksum
        assert ProcessTool.process_exists(self.pid) == True

    def test_security_protected_informations_tampering(self):
        for attrName, forgedValue in [("processName", "forged"), ("processIsProtected", False), ("processIdentity", "forged"), ("processIsRunning", False), ("checksum", "0" * 64)]:
            with self.assertRaises(PermissionError):
                setattr(self.process, attrName, forgedValue)

        assert self.process.update({"processIsProtected": False, "_processPid": 1}) == False
        assert self.process.processPid == self.pid

        # a false protection does not allow to stop senna
        data = Process(processPid=ProcessTool.get_current_process_pid(), readOnly=False).to_dict() | {"processIsProtected": False}
        with mock.patch.object(ProcessTool, "ask_process_to_stop") as askToStop:
            assert Process.__init_from_dict__(data).stop(forceStop=True) == False
            assert askToStop.called == False

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.process.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.process.from_json(payload) == False
        for payload in [b"\xff\xfe\xfd", b"{incomplete", b""]:
            assert self.process.from_bytes(payload) == False

        data = self.process.to_dict()
        for key, badValue in [("processPid", None), ("processMemoryUsage", "18"), ("processIsRunning", 1), ("processStartDatetimeIsoFormat", "not a date"), ("processChildrenPids", {})]:
            assert self.process.from_dict(data | {key: badValue}) == False, key

        assert self.process.checksum == checksum

    def test_security_program_never_confused(self):
        # same number, but another identity (another computer, or a new program) or no identity
        for otherIdentity in ["identity of another computer", ""]:
            other = Process.__init_from_dict__(self.process.to_dict() | {"processIdentity": otherIdentity})

            for method in [other.stop, other.kill, other.suspend, other.restart]:
                other._processIdentity = otherIdentity
                assert method() == False

            assert ProcessTool.process_exists(self.pid) == True
            assert ProcessTool.is_process_suspended(self.pid) == False

    def test_security_command_never_exported(self):
        for exported in (str(self.process), repr(self.process), self.process.to_json(), self.process.to_bytes().decode(BYTES_ENCODING), str(self.process.diff(Process(readOnly=False)))):
            assert "valeur-secrete" not in exported

    def test_security_checksum_tampering_detection(self):
        exported = self.process.to_dict()

        for field, alteredValue in [("processPid", 1), ("processName", "forged"), ("processIdentity", "forged")]:
            rebuilt = Process(readOnly=False)
            assert rebuilt.from_dict(exported | {field: alteredValue}) == True
            assert rebuilt.checksum != exported["checksum"]