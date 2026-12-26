"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.failedCheckSystemComponentEquality import *

class Test_failedCheckSystemComponentEquality_s(unittest.TestCase):
    """
        security testing class of the FailedCheckSystemComponentEquality

            attribute:
                failedCheckSystemComponentEquality: class to test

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

    def build_failedCheckSystemComponentEquality(self, readOnly: bool = False):
        return FailedCheckSystemComponentEquality(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedCheckSystemComponentEquality",
            event="failed check system component equality",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckSystemComponentEquality",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckSystemComponentEquality",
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
            self.failedCheckSystemComponentEquality = self.build_failedCheckSystemComponentEquality()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedCheckSystemComponentEquality.lock()
        checksum = self.failedCheckSystemComponentEquality.checksum

        for attributeName, forgedValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
                setattr(self.failedCheckSystemComponentEquality, attributeName, forgedValue)

        forgedDict = FailedCheckSystemComponentEquality(id=666, readOnly=False).to_dict()
        assert self.failedCheckSystemComponentEquality.set_target_from_instance(self.build_source()) == False
        assert self.failedCheckSystemComponentEquality.set_target_from_component(self.build_source()) == False
        assert self.failedCheckSystemComponentEquality.treat() == False
        assert self.failedCheckSystemComponentEquality.untreat() == False
        assert self.failedCheckSystemComponentEquality.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedCheckSystemComponentEquality.from_dict(forgedDict) == False
        assert self.failedCheckSystemComponentEquality.from_json(json.dumps(forgedDict)) == False
        assert self.failedCheckSystemComponentEquality.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedCheckSystemComponentEquality.readOnly == True
        assert self.failedCheckSystemComponentEquality.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedCheckSystemComponentEquality.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckSystemComponentEquality, attributeName, forgedValue)

        assert self.failedCheckSystemComponentEquality.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedCheckSystemComponentEquality.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedCheckSystemComponentEquality.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedCheckSystemComponentEquality.from_bytes(badBytes) == False

        assert self.failedCheckSystemComponentEquality.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedCheckSystemComponentEquality.from_dict(self.failedCheckSystemComponentEquality.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedCheckSystemComponentEquality.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedCheckSystemComponentEquality.targetClassName = "A" * 100_000
        assert self.failedCheckSystemComponentEquality.isConform == True
        assert FailedCheckSystemComponentEquality.__init_from_bytes__(self.failedCheckSystemComponentEquality.to_bytes()) == self.failedCheckSystemComponentEquality

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedCheckSystemComponentEquality.lock()
        checksum = self.failedCheckSystemComponentEquality.checksum

        self.failedCheckSystemComponentEquality.extraData["audit"]["history"].append(3)
        self.failedCheckSystemComponentEquality.tags.append("forged")
        self.failedCheckSystemComponentEquality.to_dict()["extraData"]["forged"] = True
        self.failedCheckSystemComponentEquality.to_dict()["tags"].append("forged")
        assert self.failedCheckSystemComponentEquality.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedCheckSystemComponentEquality.to_dict()
        target = FailedCheckSystemComponentEquality(readOnly=False)
        checksum = target.checksum

        for key in [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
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
            FailedCheckSystemComponentEquality.__init_from_dict__(self.failedCheckSystemComponentEquality.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedCheckSystemComponentEquality = self.build_failedCheckSystemComponentEquality(readOnly=True)
        rebuilt = FailedCheckSystemComponentEquality.__init_from_json__(lockedFailedCheckSystemComponentEquality.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedCheckSystemComponentEquality.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
