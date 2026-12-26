"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentComparisonErrors.incompatibleSystemComponentComparison import *

class Test_incompatibleSystemComponentComparison_s(unittest.TestCase):
    """
        security testing class of the IncompatibleSystemComponentComparison

            attribute:
                incompatibleSystemComponentComparison: class to test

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

    def build_incompatibleSystemComponentComparison(self, readOnly: bool = False):
        return IncompatibleSystemComponentComparison(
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
            eventType="incompatibleSystemComponentComparison",
            event="incompatible system component comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemComponentComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemComponentComparison",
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
            self.incompatibleSystemComponentComparison = self.build_incompatibleSystemComponentComparison()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.incompatibleSystemComponentComparison.lock()
        checksum = self.incompatibleSystemComponentComparison.checksum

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
                setattr(self.incompatibleSystemComponentComparison, attributeName, forgedValue)

        forgedDict = IncompatibleSystemComponentComparison(id=666, readOnly=False).to_dict()
        assert self.incompatibleSystemComponentComparison.set_target_from_instance(self.build_source()) == False
        assert self.incompatibleSystemComponentComparison.set_target_from_component(self.build_source()) == False
        assert self.incompatibleSystemComponentComparison.treat() == False
        assert self.incompatibleSystemComponentComparison.untreat() == False
        assert self.incompatibleSystemComponentComparison.update({"targetId": 666, "readOnly": False}) == False
        assert self.incompatibleSystemComponentComparison.from_dict(forgedDict) == False
        assert self.incompatibleSystemComponentComparison.from_json(json.dumps(forgedDict)) == False
        assert self.incompatibleSystemComponentComparison.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.incompatibleSystemComponentComparison.readOnly == True
        assert self.incompatibleSystemComponentComparison.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.incompatibleSystemComponentComparison.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleSystemComponentComparison, attributeName, forgedValue)

        assert self.incompatibleSystemComponentComparison.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.incompatibleSystemComponentComparison.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.incompatibleSystemComponentComparison.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.incompatibleSystemComponentComparison.from_bytes(badBytes) == False

        assert self.incompatibleSystemComponentComparison.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.incompatibleSystemComponentComparison.from_dict(self.incompatibleSystemComponentComparison.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.incompatibleSystemComponentComparison.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.incompatibleSystemComponentComparison.targetClassName = "A" * 100_000
        assert self.incompatibleSystemComponentComparison.isConform == True
        assert IncompatibleSystemComponentComparison.__init_from_bytes__(self.incompatibleSystemComponentComparison.to_bytes()) == self.incompatibleSystemComponentComparison

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.incompatibleSystemComponentComparison.lock()
        checksum = self.incompatibleSystemComponentComparison.checksum

        self.incompatibleSystemComponentComparison.extraData["audit"]["history"].append(3)
        self.incompatibleSystemComponentComparison.tags.append("forged")
        self.incompatibleSystemComponentComparison.to_dict()["extraData"]["forged"] = True
        self.incompatibleSystemComponentComparison.to_dict()["tags"].append("forged")
        assert self.incompatibleSystemComponentComparison.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.incompatibleSystemComponentComparison.to_dict()
        target = IncompatibleSystemComponentComparison(readOnly=False)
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
            IncompatibleSystemComponentComparison.__init_from_dict__(self.incompatibleSystemComponentComparison.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedIncompatibleSystemComponentComparison = self.build_incompatibleSystemComponentComparison(readOnly=True)
        rebuilt = IncompatibleSystemComponentComparison.__init_from_json__(lockedIncompatibleSystemComponentComparison.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedIncompatibleSystemComponentComparison.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
