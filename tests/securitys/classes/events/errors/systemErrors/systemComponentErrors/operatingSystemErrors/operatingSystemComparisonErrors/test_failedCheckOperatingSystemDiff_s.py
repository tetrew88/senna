"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemComparisonErrors.failedCheckOperatingSystemDiff import *

class Test_failedCheckOperatingSystemDiff_s(unittest.TestCase):
    """
        security testing class of the FailedCheckOperatingSystemDiff

            attribute:
                failedCheckOperatingSystemDiff: class to test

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

    def build_failedCheckOperatingSystemDiff(self, readOnly: bool = False):
        return FailedCheckOperatingSystemDiff(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="failedCheckOperatingSystemDiff",
            event="failed check operating system diff",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCheckOperatingSystemDiff",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCheckOperatingSystemDiff",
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
            self.failedCheckOperatingSystemDiff = self.build_failedCheckOperatingSystemDiff()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedCheckOperatingSystemDiff.lock()
        checksum = self.failedCheckOperatingSystemDiff.checksum

        for attributeName, forgedValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
                setattr(self.failedCheckOperatingSystemDiff, attributeName, forgedValue)

        forgedDict = FailedCheckOperatingSystemDiff(id=666, readOnly=False).to_dict()
        assert self.failedCheckOperatingSystemDiff.set_target_from_instance(self.build_source()) == False
        assert self.failedCheckOperatingSystemDiff.set_target_from_component(self.build_source()) == False
        assert self.failedCheckOperatingSystemDiff.treat() == False
        assert self.failedCheckOperatingSystemDiff.untreat() == False
        assert self.failedCheckOperatingSystemDiff.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedCheckOperatingSystemDiff.from_dict(forgedDict) == False
        assert self.failedCheckOperatingSystemDiff.from_json(json.dumps(forgedDict)) == False
        assert self.failedCheckOperatingSystemDiff.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedCheckOperatingSystemDiff.readOnly == True
        assert self.failedCheckOperatingSystemDiff.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedCheckOperatingSystemDiff.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedCheckOperatingSystemDiff, attributeName, forgedValue)

        assert self.failedCheckOperatingSystemDiff.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedCheckOperatingSystemDiff.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedCheckOperatingSystemDiff.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedCheckOperatingSystemDiff.from_bytes(badBytes) == False

        assert self.failedCheckOperatingSystemDiff.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedCheckOperatingSystemDiff.from_dict(self.failedCheckOperatingSystemDiff.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedCheckOperatingSystemDiff.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedCheckOperatingSystemDiff.targetClassName = "A" * 100_000
        assert self.failedCheckOperatingSystemDiff.isConform == True
        assert FailedCheckOperatingSystemDiff.__init_from_bytes__(self.failedCheckOperatingSystemDiff.to_bytes()) == self.failedCheckOperatingSystemDiff

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedCheckOperatingSystemDiff.lock()
        checksum = self.failedCheckOperatingSystemDiff.checksum

        self.failedCheckOperatingSystemDiff.extraData["audit"]["history"].append(3)
        self.failedCheckOperatingSystemDiff.tags.append("forged")
        self.failedCheckOperatingSystemDiff.to_dict()["extraData"]["forged"] = True
        self.failedCheckOperatingSystemDiff.to_dict()["tags"].append("forged")
        assert self.failedCheckOperatingSystemDiff.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedCheckOperatingSystemDiff.to_dict()
        target = FailedCheckOperatingSystemDiff(readOnly=False)
        checksum = target.checksum

        for key in [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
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
            FailedCheckOperatingSystemDiff.__init_from_dict__(self.failedCheckOperatingSystemDiff.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedCheckOperatingSystemDiff = self.build_failedCheckOperatingSystemDiff(readOnly=True)
        rebuilt = FailedCheckOperatingSystemDiff.__init_from_json__(lockedFailedCheckOperatingSystemDiff.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedCheckOperatingSystemDiff.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
