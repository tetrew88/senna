"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *

class Test_failedAddSystemComponentTag_s(unittest.TestCase):
    """
        security testing class of the FailedAddSystemComponentTag

            attribute:
                failedAddSystemComponentTag: class to test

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

    def build_failedAddSystemComponentTag(self, readOnly: bool = False):
        return FailedAddSystemComponentTag(
            id=1,
            targetTag="office",
            tagAction="added",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedAddSystemComponentTag",
            event="failed add system component tag",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedAddSystemComponentTag",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedAddSystemComponentTag",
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
            self.failedAddSystemComponentTag = self.build_failedAddSystemComponentTag()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedAddSystemComponentTag.lock()
        checksum = self.failedAddSystemComponentTag.checksum

        for attributeName, forgedValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
                setattr(self.failedAddSystemComponentTag, attributeName, forgedValue)

        forgedDict = FailedAddSystemComponentTag(id=666, readOnly=False).to_dict()
        assert self.failedAddSystemComponentTag.set_target_from_instance(self.build_source()) == False
        assert self.failedAddSystemComponentTag.set_target_from_component(self.build_source()) == False
        assert self.failedAddSystemComponentTag.treat() == False
        assert self.failedAddSystemComponentTag.untreat() == False
        assert self.failedAddSystemComponentTag.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedAddSystemComponentTag.from_dict(forgedDict) == False
        assert self.failedAddSystemComponentTag.from_json(json.dumps(forgedDict)) == False
        assert self.failedAddSystemComponentTag.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedAddSystemComponentTag.readOnly == True
        assert self.failedAddSystemComponentTag.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedAddSystemComponentTag.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedAddSystemComponentTag, attributeName, forgedValue)

        assert self.failedAddSystemComponentTag.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedAddSystemComponentTag.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedAddSystemComponentTag.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedAddSystemComponentTag.from_bytes(badBytes) == False

        assert self.failedAddSystemComponentTag.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedAddSystemComponentTag.from_dict(self.failedAddSystemComponentTag.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedAddSystemComponentTag.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedAddSystemComponentTag.targetClassName = "A" * 100_000
        assert self.failedAddSystemComponentTag.isConform == True
        assert FailedAddSystemComponentTag.__init_from_bytes__(self.failedAddSystemComponentTag.to_bytes()) == self.failedAddSystemComponentTag

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedAddSystemComponentTag.lock()
        checksum = self.failedAddSystemComponentTag.checksum

        self.failedAddSystemComponentTag.extraData["audit"]["history"].append(3)
        self.failedAddSystemComponentTag.tags.append("forged")
        self.failedAddSystemComponentTag.to_dict()["extraData"]["forged"] = True
        self.failedAddSystemComponentTag.to_dict()["tags"].append("forged")
        assert self.failedAddSystemComponentTag.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedAddSystemComponentTag.to_dict()
        target = FailedAddSystemComponentTag(readOnly=False)
        checksum = target.checksum

        for key in [
            "targetTag",
            "tagAction",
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
            FailedAddSystemComponentTag.__init_from_dict__(self.failedAddSystemComponentTag.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedAddSystemComponentTag = self.build_failedAddSystemComponentTag(readOnly=True)
        rebuilt = FailedAddSystemComponentTag.__init_from_json__(lockedFailedAddSystemComponentTag.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedAddSystemComponentTag.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
