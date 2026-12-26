"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentSourceName import *

class Test_failedUpdateSystemComponentSourceName_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentSourceName

            attribute:
                failedUpdateSystemComponentSourceName: class to test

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

    def build_failedUpdateSystemComponentSourceName(self, readOnly: bool = False):
        return FailedUpdateSystemComponentSourceName(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedUpdateSystemComponentSourceName",
            event="failed update system component source name",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentSourceName",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentSourceName",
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
            self.failedUpdateSystemComponentSourceName = self.build_failedUpdateSystemComponentSourceName()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUpdateSystemComponentSourceName.lock()
        checksum = self.failedUpdateSystemComponentSourceName.checksum

        for attributeName, forgedValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
                setattr(self.failedUpdateSystemComponentSourceName, attributeName, forgedValue)

        forgedDict = FailedUpdateSystemComponentSourceName(id=666, readOnly=False).to_dict()
        assert self.failedUpdateSystemComponentSourceName.set_target_from_instance(self.build_source()) == False
        assert self.failedUpdateSystemComponentSourceName.set_target_from_component(self.build_source()) == False
        assert self.failedUpdateSystemComponentSourceName.treat() == False
        assert self.failedUpdateSystemComponentSourceName.untreat() == False
        assert self.failedUpdateSystemComponentSourceName.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUpdateSystemComponentSourceName.from_dict(forgedDict) == False
        assert self.failedUpdateSystemComponentSourceName.from_json(json.dumps(forgedDict)) == False
        assert self.failedUpdateSystemComponentSourceName.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUpdateSystemComponentSourceName.readOnly == True
        assert self.failedUpdateSystemComponentSourceName.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUpdateSystemComponentSourceName.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentSourceName, attributeName, forgedValue)

        assert self.failedUpdateSystemComponentSourceName.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUpdateSystemComponentSourceName.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUpdateSystemComponentSourceName.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUpdateSystemComponentSourceName.from_bytes(badBytes) == False

        assert self.failedUpdateSystemComponentSourceName.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUpdateSystemComponentSourceName.from_dict(self.failedUpdateSystemComponentSourceName.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUpdateSystemComponentSourceName.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUpdateSystemComponentSourceName.targetClassName = "A" * 100_000
        assert self.failedUpdateSystemComponentSourceName.isConform == True
        assert FailedUpdateSystemComponentSourceName.__init_from_bytes__(self.failedUpdateSystemComponentSourceName.to_bytes()) == self.failedUpdateSystemComponentSourceName

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUpdateSystemComponentSourceName.lock()
        checksum = self.failedUpdateSystemComponentSourceName.checksum

        self.failedUpdateSystemComponentSourceName.extraData["audit"]["history"].append(3)
        self.failedUpdateSystemComponentSourceName.tags.append("forged")
        self.failedUpdateSystemComponentSourceName.modifiedKeys.append("forged")
        self.failedUpdateSystemComponentSourceName.to_dict()["extraData"]["forged"] = True
        self.failedUpdateSystemComponentSourceName.to_dict()["tags"].append("forged")
        assert self.failedUpdateSystemComponentSourceName.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUpdateSystemComponentSourceName.to_dict()
        target = FailedUpdateSystemComponentSourceName(readOnly=False)
        checksum = target.checksum

        for key in [
            "metadataField",
            "modifiedKeys",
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
            FailedUpdateSystemComponentSourceName.__init_from_dict__(self.failedUpdateSystemComponentSourceName.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUpdateSystemComponentSourceName = self.build_failedUpdateSystemComponentSourceName(readOnly=True)
        rebuilt = FailedUpdateSystemComponentSourceName.__init_from_json__(lockedFailedUpdateSystemComponentSourceName.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUpdateSystemComponentSourceName.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
