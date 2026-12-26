"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStorageErrors.failedLoadOperatingSystem import *

class Test_failedLoadOperatingSystem_s(unittest.TestCase):
    """
        security testing class of the FailedLoadOperatingSystem

            attribute:
                failedLoadOperatingSystem: class to test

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

    def build_failedLoadOperatingSystem(self, readOnly: bool = False):
        return FailedLoadOperatingSystem(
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
            eventType="failedLoadOperatingSystem",
            event="failed load operating system",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadOperatingSystem",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadOperatingSystem",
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
            self.failedLoadOperatingSystem = self.build_failedLoadOperatingSystem()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedLoadOperatingSystem.lock()
        checksum = self.failedLoadOperatingSystem.checksum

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
                setattr(self.failedLoadOperatingSystem, attributeName, forgedValue)

        forgedDict = FailedLoadOperatingSystem(id=666, readOnly=False).to_dict()
        assert self.failedLoadOperatingSystem.set_target_from_instance(self.build_source()) == False
        assert self.failedLoadOperatingSystem.set_target_from_component(self.build_source()) == False
        assert self.failedLoadOperatingSystem.treat() == False
        assert self.failedLoadOperatingSystem.untreat() == False
        assert self.failedLoadOperatingSystem.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedLoadOperatingSystem.from_dict(forgedDict) == False
        assert self.failedLoadOperatingSystem.from_json(json.dumps(forgedDict)) == False
        assert self.failedLoadOperatingSystem.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedLoadOperatingSystem.readOnly == True
        assert self.failedLoadOperatingSystem.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedLoadOperatingSystem.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadOperatingSystem, attributeName, forgedValue)

        assert self.failedLoadOperatingSystem.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedLoadOperatingSystem.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedLoadOperatingSystem.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedLoadOperatingSystem.from_bytes(badBytes) == False

        assert self.failedLoadOperatingSystem.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedLoadOperatingSystem.from_dict(self.failedLoadOperatingSystem.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedLoadOperatingSystem.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedLoadOperatingSystem.targetClassName = "A" * 100_000
        assert self.failedLoadOperatingSystem.isConform == True
        assert FailedLoadOperatingSystem.__init_from_bytes__(self.failedLoadOperatingSystem.to_bytes()) == self.failedLoadOperatingSystem

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedLoadOperatingSystem.lock()
        checksum = self.failedLoadOperatingSystem.checksum

        self.failedLoadOperatingSystem.extraData["audit"]["history"].append(3)
        self.failedLoadOperatingSystem.tags.append("forged")
        self.failedLoadOperatingSystem.to_dict()["extraData"]["forged"] = True
        self.failedLoadOperatingSystem.to_dict()["tags"].append("forged")
        assert self.failedLoadOperatingSystem.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedLoadOperatingSystem.to_dict()
        target = FailedLoadOperatingSystem(readOnly=False)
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
            FailedLoadOperatingSystem.__init_from_dict__(self.failedLoadOperatingSystem.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedLoadOperatingSystem = self.build_failedLoadOperatingSystem(readOnly=True)
        rebuilt = FailedLoadOperatingSystem.__init_from_json__(lockedFailedLoadOperatingSystem.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedLoadOperatingSystem.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
