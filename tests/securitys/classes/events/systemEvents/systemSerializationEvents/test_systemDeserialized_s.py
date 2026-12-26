"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *

class Test_systemDeserialized_s(unittest.TestCase):
    """
        security testing class of the SystemDeserialized

            attribute:
                systemDeserialized: class to test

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

    def build_systemDeserialized(self, readOnly: bool = False):
        return SystemDeserialized(
            id=1,
            serializationFormat="json",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemDeserialized",
            event="system deserialized",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemDeserialized",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemDeserialized",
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
            self.systemDeserialized = self.build_systemDeserialized()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemDeserialized.lock()
        checksum = self.systemDeserialized.checksum

        for attributeName, forgedValue in [
            ("serializationFormat", "bytes"),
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
                setattr(self.systemDeserialized, attributeName, forgedValue)

        forgedDict = SystemDeserialized(id=666, readOnly=False).to_dict()
        assert self.systemDeserialized.set_target_from_instance(self.build_source()) == False
        assert self.systemDeserialized.set_target_from_system(self.build_source()) == False
        assert self.systemDeserialized.treat() == False
        assert self.systemDeserialized.untreat() == False
        assert self.systemDeserialized.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemDeserialized.from_dict(forgedDict) == False
        assert self.systemDeserialized.from_json(json.dumps(forgedDict)) == False
        assert self.systemDeserialized.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemDeserialized.readOnly == True
        assert self.systemDeserialized.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemDeserialized.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemDeserialized, attributeName, forgedValue)

        assert self.systemDeserialized.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemDeserialized.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemDeserialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemDeserialized.from_bytes(badBytes) == False

        assert self.systemDeserialized.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemDeserialized.from_dict(self.systemDeserialized.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemDeserialized.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemDeserialized.targetClassName = "A" * 100_000
        assert self.systemDeserialized.isConform == True
        assert SystemDeserialized.__init_from_bytes__(self.systemDeserialized.to_bytes()) == self.systemDeserialized

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemDeserialized.lock()
        checksum = self.systemDeserialized.checksum

        self.systemDeserialized.extraData["audit"]["history"].append(3)
        self.systemDeserialized.tags.append("forged")
        self.systemDeserialized.to_dict()["extraData"]["forged"] = True
        self.systemDeserialized.to_dict()["tags"].append("forged")
        assert self.systemDeserialized.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemDeserialized.to_dict()
        target = SystemDeserialized(readOnly=False)
        checksum = target.checksum

        for key in [
            "serializationFormat",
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
            SystemDeserialized.__init_from_dict__(self.systemDeserialized.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemDeserialized = self.build_systemDeserialized(readOnly=True)
        rebuilt = SystemDeserialized.__init_from_json__(lockedSystemDeserialized.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemDeserialized.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"

    def test_security_addresses_of_the_system_are_not_in_the_class(self):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.systemDeserialized.set_target_from_instance(source) == True
        assert "198.51.100.7" not in self.systemDeserialized.to_json()
        assert "02:00:00:aa:bb:01" not in self.systemDeserialized.to_json()
        assert "198.51.100.7" not in str(self.systemDeserialized)
