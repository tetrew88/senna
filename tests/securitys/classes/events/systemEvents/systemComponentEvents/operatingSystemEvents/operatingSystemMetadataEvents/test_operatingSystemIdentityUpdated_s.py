"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemIdentityUpdated import *

class Test_operatingSystemIdentityUpdated_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemIdentityUpdated

            attribute:
                operatingSystemIdentityUpdated: class to test

            test scenarios:
                readonly_bypass_attempts
                protected_attributes_tampering
                malicious_and_corrupted_payloads
                oversized_payload_resilience
                readonly_containers_cannot_be_mutated
                missing_or_corrupted_key_changes_nothing
                forged_identity_is_rejected
                locked_source_stays_locked
    """

    def build_operatingSystemIdentityUpdated(self, readOnly: bool = False):
        return OperatingSystemIdentityUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
            targetOperatingSystemRelease="11",
            targetOperatingSystemVersion="10.0.26100",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="operatingSystemIdentityUpdated",
            event="operating system identity updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemIdentityUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemIdentityUpdated",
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
            self.operatingSystemIdentityUpdated = self.build_operatingSystemIdentityUpdated()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.operatingSystemIdentityUpdated.lock()
        checksum = self.operatingSystemIdentityUpdated.checksum

        for attributeName, forgedValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
            ("targetOperatingSystemRelease", "12"),
            ("targetOperatingSystemVersion", "12.0.1"),
            ("targetComponentName", "new component"),
            ("targetComponentType", "soundCard"),
            ("targetSystemId", 8),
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
                setattr(self.operatingSystemIdentityUpdated, attributeName, forgedValue)

        forgedDict = OperatingSystemIdentityUpdated(id=666, readOnly=False).to_dict()
        assert self.operatingSystemIdentityUpdated.set_target_from_instance(self.build_source()) == False
        assert self.operatingSystemIdentityUpdated.set_target_from_component(self.build_source()) == False
        assert self.operatingSystemIdentityUpdated.treat() == False
        assert self.operatingSystemIdentityUpdated.untreat() == False
        assert self.operatingSystemIdentityUpdated.update({"targetId": 666, "readOnly": False}) == False
        assert self.operatingSystemIdentityUpdated.from_dict(forgedDict) == False
        assert self.operatingSystemIdentityUpdated.from_json(json.dumps(forgedDict)) == False
        assert self.operatingSystemIdentityUpdated.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.operatingSystemIdentityUpdated.readOnly == True
        assert self.operatingSystemIdentityUpdated.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.operatingSystemIdentityUpdated.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemIdentityUpdated, attributeName, forgedValue)

        assert self.operatingSystemIdentityUpdated.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.operatingSystemIdentityUpdated.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.operatingSystemIdentityUpdated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.operatingSystemIdentityUpdated.from_bytes(badBytes) == False

        assert self.operatingSystemIdentityUpdated.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.operatingSystemIdentityUpdated.from_dict(self.operatingSystemIdentityUpdated.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.operatingSystemIdentityUpdated.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.operatingSystemIdentityUpdated.targetClassName = "A" * 100_000
        assert self.operatingSystemIdentityUpdated.isConform == True
        assert OperatingSystemIdentityUpdated.__init_from_bytes__(self.operatingSystemIdentityUpdated.to_bytes()) == self.operatingSystemIdentityUpdated

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.operatingSystemIdentityUpdated.lock()
        checksum = self.operatingSystemIdentityUpdated.checksum

        self.operatingSystemIdentityUpdated.extraData["audit"]["history"].append(3)
        self.operatingSystemIdentityUpdated.tags.append("forged")
        self.operatingSystemIdentityUpdated.modifiedKeys.append("forged")
        self.operatingSystemIdentityUpdated.to_dict()["extraData"]["forged"] = True
        self.operatingSystemIdentityUpdated.to_dict()["tags"].append("forged")
        assert self.operatingSystemIdentityUpdated.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.operatingSystemIdentityUpdated.to_dict()
        target = OperatingSystemIdentityUpdated(readOnly=False)
        checksum = target.checksum

        for key in [
            "modifiedKeys",
            "metadataField",
            "targetOperatingSystemRelease",
            "targetOperatingSystemVersion",
            "targetComponentName",
            "targetComponentType",
            "targetSystemId",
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
            OperatingSystemIdentityUpdated.__init_from_dict__(self.operatingSystemIdentityUpdated.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedOperatingSystemIdentityUpdated = self.build_operatingSystemIdentityUpdated(readOnly=True)
        rebuilt = OperatingSystemIdentityUpdated.__init_from_json__(lockedOperatingSystemIdentityUpdated.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedOperatingSystemIdentityUpdated.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
