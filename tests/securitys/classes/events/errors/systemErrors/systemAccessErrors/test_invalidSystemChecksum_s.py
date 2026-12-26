"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.invalidSystemChecksum import *

class Test_invalidSystemChecksum_s(unittest.TestCase):
    """
        security testing class of the InvalidSystemChecksum

            attribute:
                invalidSystemChecksum: class to test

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

    def build_invalidSystemChecksum(self, readOnly: bool = False):
        return InvalidSystemChecksum(
            id=1,
            expectedChecksum="aaaaaaaa",
            actualChecksum="bbbbbbbb",
            accessorName="test user",
            accessType="read",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="invalidSystemChecksum",
            event="invalid system checksum",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="InvalidSystemChecksum",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="InvalidSystemChecksum",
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
            self.invalidSystemChecksum = self.build_invalidSystemChecksum()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.invalidSystemChecksum.lock()
        checksum = self.invalidSystemChecksum.checksum

        for attributeName, forgedValue in [
            ("expectedChecksum", "cccccccc"),
            ("actualChecksum", "dddddddd"),
            ("accessorName", "new user"),
            ("accessType", "write"),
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
                setattr(self.invalidSystemChecksum, attributeName, forgedValue)

        forgedDict = InvalidSystemChecksum(id=666, readOnly=False).to_dict()
        assert self.invalidSystemChecksum.set_target_from_instance(self.build_source()) == False
        assert self.invalidSystemChecksum.set_target_from_system(self.build_source()) == False
        assert self.invalidSystemChecksum.treat() == False
        assert self.invalidSystemChecksum.untreat() == False
        assert self.invalidSystemChecksum.update({"targetId": 666, "readOnly": False}) == False
        assert self.invalidSystemChecksum.from_dict(forgedDict) == False
        assert self.invalidSystemChecksum.from_json(json.dumps(forgedDict)) == False
        assert self.invalidSystemChecksum.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.invalidSystemChecksum.readOnly == True
        assert self.invalidSystemChecksum.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.invalidSystemChecksum.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.invalidSystemChecksum, attributeName, forgedValue)

        assert self.invalidSystemChecksum.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.invalidSystemChecksum.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.invalidSystemChecksum.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.invalidSystemChecksum.from_bytes(badBytes) == False

        assert self.invalidSystemChecksum.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.invalidSystemChecksum.from_dict(self.invalidSystemChecksum.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.invalidSystemChecksum.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.invalidSystemChecksum.targetClassName = "A" * 100_000
        assert self.invalidSystemChecksum.isConform == True
        assert InvalidSystemChecksum.__init_from_bytes__(self.invalidSystemChecksum.to_bytes()) == self.invalidSystemChecksum

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.invalidSystemChecksum.lock()
        checksum = self.invalidSystemChecksum.checksum

        self.invalidSystemChecksum.extraData["audit"]["history"].append(3)
        self.invalidSystemChecksum.tags.append("forged")
        self.invalidSystemChecksum.to_dict()["extraData"]["forged"] = True
        self.invalidSystemChecksum.to_dict()["tags"].append("forged")
        assert self.invalidSystemChecksum.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.invalidSystemChecksum.to_dict()
        target = InvalidSystemChecksum(readOnly=False)
        checksum = target.checksum

        for key in [
            "expectedChecksum",
            "actualChecksum",
            "accessorName",
            "accessType",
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
            InvalidSystemChecksum.__init_from_dict__(self.invalidSystemChecksum.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedInvalidSystemChecksum = self.build_invalidSystemChecksum(readOnly=True)
        rebuilt = InvalidSystemChecksum.__init_from_json__(lockedInvalidSystemChecksum.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedInvalidSystemChecksum.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"

    def test_security_addresses_of_the_system_are_not_in_the_class(self):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.invalidSystemChecksum.set_target_from_instance(source) == True
        assert "198.51.100.7" not in self.invalidSystemChecksum.to_json()
        assert "02:00:00:aa:bb:01" not in self.invalidSystemChecksum.to_json()
        assert "198.51.100.7" not in str(self.invalidSystemChecksum)
