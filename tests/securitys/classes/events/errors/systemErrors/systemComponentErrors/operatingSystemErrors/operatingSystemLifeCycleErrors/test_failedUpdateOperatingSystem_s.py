"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemLifeCycleErrors.failedUpdateOperatingSystem import *

class Test_failedUpdateOperatingSystem_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateOperatingSystem

            attribute:
                failedUpdateOperatingSystem: class to test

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

    def build_failedUpdateOperatingSystem(self, readOnly: bool = False):
        return FailedUpdateOperatingSystem(
            id=1,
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
            eventType="failedUpdateOperatingSystem",
            event="failed update operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateOperatingSystem",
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
            self.failedUpdateOperatingSystem = self.build_failedUpdateOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUpdateOperatingSystem.lock()
        checksum = self.failedUpdateOperatingSystem.checksum

        for attributeName, forgedValue in [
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
                setattr(self.failedUpdateOperatingSystem, attributeName, forgedValue)

        forgedDict = FailedUpdateOperatingSystem(id=666, readOnly=False).to_dict()
        assert self.failedUpdateOperatingSystem.set_target_from_instance(self.build_source()) == False
        assert self.failedUpdateOperatingSystem.set_target_from_component(self.build_source()) == False
        assert self.failedUpdateOperatingSystem.treat() == False
        assert self.failedUpdateOperatingSystem.untreat() == False
        assert self.failedUpdateOperatingSystem.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUpdateOperatingSystem.from_dict(forgedDict) == False
        assert self.failedUpdateOperatingSystem.from_json(json.dumps(forgedDict)) == False
        assert self.failedUpdateOperatingSystem.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUpdateOperatingSystem.readOnly == True
        assert self.failedUpdateOperatingSystem.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUpdateOperatingSystem.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateOperatingSystem, attributeName, forgedValue)

        assert self.failedUpdateOperatingSystem.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUpdateOperatingSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUpdateOperatingSystem.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUpdateOperatingSystem.from_bytes(badBytes) == False

        assert self.failedUpdateOperatingSystem.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUpdateOperatingSystem.from_dict(self.failedUpdateOperatingSystem.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUpdateOperatingSystem.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUpdateOperatingSystem.targetClassName = "A" * 100_000
        assert self.failedUpdateOperatingSystem.isConform == True
        assert FailedUpdateOperatingSystem.__init_from_bytes__(self.failedUpdateOperatingSystem.to_bytes()) == self.failedUpdateOperatingSystem

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUpdateOperatingSystem.lock()
        checksum = self.failedUpdateOperatingSystem.checksum

        self.failedUpdateOperatingSystem.extraData["audit"]["history"].append(3)
        self.failedUpdateOperatingSystem.tags.append("forged")
        self.failedUpdateOperatingSystem.to_dict()["extraData"]["forged"] = True
        self.failedUpdateOperatingSystem.to_dict()["tags"].append("forged")
        assert self.failedUpdateOperatingSystem.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUpdateOperatingSystem.to_dict()
        target = FailedUpdateOperatingSystem(readOnly=False)
        checksum = target.checksum

        for key in [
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
            FailedUpdateOperatingSystem.__init_from_dict__(self.failedUpdateOperatingSystem.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUpdateOperatingSystem = self.build_failedUpdateOperatingSystem(readOnly=True)
        rebuilt = FailedUpdateOperatingSystem.__init_from_json__(lockedFailedUpdateOperatingSystem.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUpdateOperatingSystem.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
