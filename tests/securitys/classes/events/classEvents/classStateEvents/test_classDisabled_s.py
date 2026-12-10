"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classDisabled import *

class Test_classDisabled_s(unittest.TestCase):
    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvt = ClassDisabled(id=1, targetId=42, readOnly=True)
        self.writableEvt = ClassDisabled(id=2, targetId=10, readOnly=False)

    def test_security_readonly_and_protected_attributes(self):
        for attr, val in [("stateName", "readOnly"), ("newState", "True"), ("targetId", 999), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvt, attr, val)

        assert self.lockedEvt.set_target_from_instance(MainClass(id=666)) == False
        assert self.lockedEvt.update({"newState": "True", "readOnly": False}) == False

        for attr, val in [("uuid", "0" * 36), ("checksum", "0" * 64), ("isConform", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEvt, attr, val)

    def test_security_corrupted_payloads_and_checksum(self):
        assert self.writableEvt.from_json("{invalid") == False
        assert self.writableEvt.from_bytes(b"\xff\xfe") == False
        assert self.writableEvt.update({"_newState": "True", "_readOnly": True}) == False

        exported = self.writableEvt.to_dict()
        tampered = exported.copy()
        tampered["newState"] = "True"
        rebuilt = ClassDisabled(readOnly=False)
        assert rebuilt.from_dict(tampered) == True
        assert rebuilt.checksum != exported["checksum"]