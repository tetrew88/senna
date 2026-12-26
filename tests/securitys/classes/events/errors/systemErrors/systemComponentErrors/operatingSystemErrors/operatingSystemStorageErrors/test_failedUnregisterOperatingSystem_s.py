"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedUnregisterOperatingSystem import *

class Test_failedUnregisterOperatingSystem_s(unittest.TestCase):
    """
        security testing class of the FailedUnregisterOperatingSystem

            attribute:
                failedUnregisterOperatingSystem: class to test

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

    def build_failedUnregisterOperatingSystem(self, readOnly: bool = False):
        return FailedUnregisterOperatingSystem(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="failedUnregisterOperatingSystem",
            event="failed unregister operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUnregisterOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUnregisterOperatingSystem",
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
            self.failedUnregisterOperatingSystem = self.build_failedUnregisterOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUnregisterOperatingSystem.lock()
        checksum = self.failedUnregisterOperatingSystem.checksum

        for attributeName, forgedValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
                setattr(self.failedUnregisterOperatingSystem, attributeName, forgedValue)

        forgedDict = FailedUnregisterOperatingSystem(id=666, readOnly=False).to_dict()
        assert self.failedUnregisterOperatingSystem.set_target_from_instance(self.build_source()) == False
        assert self.failedUnregisterOperatingSystem.set_target_from_component(self.build_source()) == False
        assert self.failedUnregisterOperatingSystem.treat() == False
        assert self.failedUnregisterOperatingSystem.untreat() == False
        assert self.failedUnregisterOperatingSystem.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUnregisterOperatingSystem.from_dict(forgedDict) == False
        assert self.failedUnregisterOperatingSystem.from_json(json.dumps(forgedDict)) == False
        assert self.failedUnregisterOperatingSystem.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUnregisterOperatingSystem.readOnly == True
        assert self.failedUnregisterOperatingSystem.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUnregisterOperatingSystem.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUnregisterOperatingSystem, attributeName, forgedValue)

        assert self.failedUnregisterOperatingSystem.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUnregisterOperatingSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUnregisterOperatingSystem.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUnregisterOperatingSystem.from_bytes(badBytes) == False

        assert self.failedUnregisterOperatingSystem.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUnregisterOperatingSystem.from_dict(self.failedUnregisterOperatingSystem.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUnregisterOperatingSystem.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUnregisterOperatingSystem.targetClassName = "A" * 100_000
        assert self.failedUnregisterOperatingSystem.isConform == True
        assert FailedUnregisterOperatingSystem.__init_from_bytes__(self.failedUnregisterOperatingSystem.to_bytes()) == self.failedUnregisterOperatingSystem

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUnregisterOperatingSystem.lock()
        checksum = self.failedUnregisterOperatingSystem.checksum

        self.failedUnregisterOperatingSystem.extraData["audit"]["history"].append(3)
        self.failedUnregisterOperatingSystem.tags.append("forged")
        self.failedUnregisterOperatingSystem.to_dict()["extraData"]["forged"] = True
        self.failedUnregisterOperatingSystem.to_dict()["tags"].append("forged")
        assert self.failedUnregisterOperatingSystem.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUnregisterOperatingSystem.to_dict()
        target = FailedUnregisterOperatingSystem(readOnly=False)
        checksum = target.checksum

        for key in [
            "storageName",
            "storageAction",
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
            FailedUnregisterOperatingSystem.__init_from_dict__(self.failedUnregisterOperatingSystem.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUnregisterOperatingSystem = self.build_failedUnregisterOperatingSystem(readOnly=True)
        rebuilt = FailedUnregisterOperatingSystem.__init_from_json__(lockedFailedUnregisterOperatingSystem.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUnregisterOperatingSystem.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
