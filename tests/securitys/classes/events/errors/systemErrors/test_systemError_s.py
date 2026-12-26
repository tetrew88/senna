"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemError import *

class Test_systemError_s(unittest.TestCase):
    """
        security testing class of the SystemError

            attribute:
                systemError: class to test

            test scenarios:
                readonly_bypass_attempts
                protected_attributes_tampering
                malicious_and_corrupted_payloads
                oversized_payload_resilience
                readonly_containers_cannot_be_mutated
                missing_or_corrupted_key_changes_nothing
                forged_identity_is_rejected
                locked_source_stays_locked
                addresses_of_the_system_are_not_in_the_class
    """

    def build_systemError(self, readOnly: bool = False):
        return SystemError(
            id=1,
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemError",
            event="system error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemError",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["testTag", "nested"],
            sourceName="testSource",
            timeToLive=0,
            priority=2
        )

    def setUp(self):
        with freeze_time("2026-01-01 10:00:00"):
            self.systemError = self.build_systemError()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemError.lock()
        checksum = self.systemError.checksum

        for attributeName, forgedValue in [
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
            ("targetId", 43),
            ("targetClassUuid", "new-target-uuid"),
            ("targetClassName", "NewTarget"),
            ("targetClassId", 11),
            ("targetClassCode", 257),
            ("id", 999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemError, attributeName, forgedValue)

        forgedDict = SystemError(id=666, readOnly=False).to_dict()
        assert self.systemError.set_target_from_instance(self.build_source()) == False
        assert self.systemError.set_target_from_system(self.build_source()) == False
        assert self.systemError.treat() == False
        assert self.systemError.untreat() == False
        assert self.systemError.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemError.from_dict(forgedDict) == False
        assert self.systemError.from_json(json.dumps(forgedDict)) == False
        assert self.systemError.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemError.readOnly == True
        assert self.systemError.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemError.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemError, attributeName, forgedValue)

        assert self.systemError.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemError.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemError.from_bytes(badBytes) == False

        assert self.systemError.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemError.from_dict(self.systemError.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemError.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemError.targetClassName = "A" * 100_000
        assert self.systemError.isConform == True
        assert SystemError.__init_from_bytes__(self.systemError.to_bytes()) == self.systemError

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemError.lock()
        checksum = self.systemError.checksum

        self.systemError.extraData["audit"]["history"].append(3)
        self.systemError.tags.append("forged")
        self.systemError.to_dict()["extraData"]["forged"] = True
        self.systemError.to_dict()["tags"].append("forged")
        assert self.systemError.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemError.to_dict()
        target = SystemError(readOnly=False)
        checksum = target.checksum

        for key in [
            "targetSystemName",
            "targetSystemMachine",
            "targetSystemComponentCount",
            "targetId",
            "targetClassUuid",
            "targetClassName",
            "targetClassId",
            "targetClassCode",
            "eventId",
            "eventType",
            "event",
            "subEvent",
            "eventCode",
            "eventLevel",
            "processed",
            "eventDatetimeIsoFormat",
            "id",
            "readOnly",
            "classId",
            "classType",
            "classCode",
            "classLevel",
            "className",
            "classDescription",
            "description",
            "extraData",
            "tags",
            "sourceName",
            "timeToLive",
            "priority",
            "isActive",
            "uuid",
            "instantiationDatetimeIsoFormat",
            "lastModificationDatetimeIsoFormat",
            "instanceVersion"
        ]:
            truncated = data.copy()
            del truncated[key]
            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key

            # a bad uuid or a bad instanceVersion is not refused by from_dict but by the conformity
            if key not in ["uuid", "instanceVersion"]:
                assert target.from_dict(data | {key: object()}) == False, key
                assert target.checksum == checksum, key

    def test_security_forged_identity_is_rejected(self):
        with self.assertRaises(TypeError):
            SystemError.__init_from_dict__(self.systemError.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemError = self.build_systemError(readOnly=True)
        rebuilt = SystemError.__init_from_json__(lockedSystemError.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemError.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"

    def test_security_addresses_of_the_system_are_not_in_the_class(self):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.systemError.set_target_from_instance(source) == True
        assert "198.51.100.7" not in self.systemError.to_json()
        assert "02:00:00:aa:bb:01" not in self.systemError.to_json()
        assert "198.51.100.7" not in str(self.systemError)
