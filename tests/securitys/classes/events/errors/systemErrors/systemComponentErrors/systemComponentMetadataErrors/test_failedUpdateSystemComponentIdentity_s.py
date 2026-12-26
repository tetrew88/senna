"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentMetadataErrors.failedUpdateSystemComponentIdentity import *

class Test_failedUpdateSystemComponentIdentity_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemComponentIdentity

            attribute:
                failedUpdateSystemComponentIdentity: class to test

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

    def build_failedUpdateSystemComponentIdentity(self, readOnly: bool = False):
        return FailedUpdateSystemComponentIdentity(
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
            eventType="failedUpdateSystemComponentIdentity",
            event="failed update system component identity",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemComponentIdentity",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemComponentIdentity",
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
            self.failedUpdateSystemComponentIdentity = self.build_failedUpdateSystemComponentIdentity()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUpdateSystemComponentIdentity.lock()
        checksum = self.failedUpdateSystemComponentIdentity.checksum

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
                setattr(self.failedUpdateSystemComponentIdentity, attributeName, forgedValue)

        forgedDict = FailedUpdateSystemComponentIdentity(id=666, readOnly=False).to_dict()
        assert self.failedUpdateSystemComponentIdentity.set_target_from_instance(self.build_source()) == False
        assert self.failedUpdateSystemComponentIdentity.set_target_from_component(self.build_source()) == False
        assert self.failedUpdateSystemComponentIdentity.treat() == False
        assert self.failedUpdateSystemComponentIdentity.untreat() == False
        assert self.failedUpdateSystemComponentIdentity.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUpdateSystemComponentIdentity.from_dict(forgedDict) == False
        assert self.failedUpdateSystemComponentIdentity.from_json(json.dumps(forgedDict)) == False
        assert self.failedUpdateSystemComponentIdentity.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUpdateSystemComponentIdentity.readOnly == True
        assert self.failedUpdateSystemComponentIdentity.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUpdateSystemComponentIdentity.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemComponentIdentity, attributeName, forgedValue)

        assert self.failedUpdateSystemComponentIdentity.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUpdateSystemComponentIdentity.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUpdateSystemComponentIdentity.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUpdateSystemComponentIdentity.from_bytes(badBytes) == False

        assert self.failedUpdateSystemComponentIdentity.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUpdateSystemComponentIdentity.from_dict(self.failedUpdateSystemComponentIdentity.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUpdateSystemComponentIdentity.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUpdateSystemComponentIdentity.targetClassName = "A" * 100_000
        assert self.failedUpdateSystemComponentIdentity.isConform == True
        assert FailedUpdateSystemComponentIdentity.__init_from_bytes__(self.failedUpdateSystemComponentIdentity.to_bytes()) == self.failedUpdateSystemComponentIdentity

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUpdateSystemComponentIdentity.lock()
        checksum = self.failedUpdateSystemComponentIdentity.checksum

        self.failedUpdateSystemComponentIdentity.extraData["audit"]["history"].append(3)
        self.failedUpdateSystemComponentIdentity.tags.append("forged")
        self.failedUpdateSystemComponentIdentity.modifiedKeys.append("forged")
        self.failedUpdateSystemComponentIdentity.to_dict()["extraData"]["forged"] = True
        self.failedUpdateSystemComponentIdentity.to_dict()["tags"].append("forged")
        assert self.failedUpdateSystemComponentIdentity.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUpdateSystemComponentIdentity.to_dict()
        target = FailedUpdateSystemComponentIdentity(readOnly=False)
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
            FailedUpdateSystemComponentIdentity.__init_from_dict__(self.failedUpdateSystemComponentIdentity.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUpdateSystemComponentIdentity = self.build_failedUpdateSystemComponentIdentity(readOnly=True)
        rebuilt = FailedUpdateSystemComponentIdentity.__init_from_json__(lockedFailedUpdateSystemComponentIdentity.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUpdateSystemComponentIdentity.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
