"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemComponentAdded import *

class Test_systemComponentAdded_s(unittest.TestCase):
    """
        security testing class of the SystemComponentAdded

            attribute:
                systemComponentAdded: class to test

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

    def build_systemComponentAdded(self, readOnly: bool = False):
        return SystemComponentAdded(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentAdded",
            event="system component added",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentAdded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentAdded",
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
            self.systemComponentAdded = self.build_systemComponentAdded()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemComponentAdded.lock()
        checksum = self.systemComponentAdded.checksum

        for attributeName, forgedValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
                setattr(self.systemComponentAdded, attributeName, forgedValue)

        forgedDict = SystemComponentAdded(id=666, readOnly=False).to_dict()
        assert self.systemComponentAdded.set_target_from_instance(self.build_source()) == False
        assert self.systemComponentAdded.set_target_from_system(self.build_source()) == False
        assert self.systemComponentAdded.treat() == False
        assert self.systemComponentAdded.untreat() == False
        assert self.systemComponentAdded.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemComponentAdded.from_dict(forgedDict) == False
        assert self.systemComponentAdded.from_json(json.dumps(forgedDict)) == False
        assert self.systemComponentAdded.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemComponentAdded.readOnly == True
        assert self.systemComponentAdded.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemComponentAdded.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentAdded, attributeName, forgedValue)

        assert self.systemComponentAdded.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemComponentAdded.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemComponentAdded.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemComponentAdded.from_bytes(badBytes) == False

        assert self.systemComponentAdded.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemComponentAdded.from_dict(self.systemComponentAdded.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemComponentAdded.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemComponentAdded.targetClassName = "A" * 100_000
        assert self.systemComponentAdded.isConform == True
        assert SystemComponentAdded.__init_from_bytes__(self.systemComponentAdded.to_bytes()) == self.systemComponentAdded

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemComponentAdded.lock()
        checksum = self.systemComponentAdded.checksum

        self.systemComponentAdded.extraData["audit"]["history"].append(3)
        self.systemComponentAdded.tags.append("forged")
        self.systemComponentAdded.modifiedKeys.append("forged")
        self.systemComponentAdded.to_dict()["extraData"]["forged"] = True
        self.systemComponentAdded.to_dict()["tags"].append("forged")
        assert self.systemComponentAdded.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemComponentAdded.to_dict()
        target = SystemComponentAdded(readOnly=False)
        checksum = target.checksum

        for key in [
            "modifiedKeys",
            "metadataField",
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
            SystemComponentAdded.__init_from_dict__(self.systemComponentAdded.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemComponentAdded = self.build_systemComponentAdded(readOnly=True)
        rebuilt = SystemComponentAdded.__init_from_json__(lockedSystemComponentAdded.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemComponentAdded.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"

    def test_security_addresses_of_the_system_are_not_in_the_class(self):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.systemComponentAdded.set_target_from_instance(source) == True
        assert "198.51.100.7" not in self.systemComponentAdded.to_json()
        assert "02:00:00:aa:bb:01" not in self.systemComponentAdded.to_json()
        assert "198.51.100.7" not in str(self.systemComponentAdded)
