"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemLockedError import *

class Test_operatingSystemLockedError_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemLockedError

            attribute:
                operatingSystemLockedError: class to test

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

    def build_operatingSystemLockedError(self, readOnly: bool = False):
        return OperatingSystemLockedError(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="operatingSystemLockedError",
            event="operating system locked error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemLockedError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemLockedError",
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
            self.operatingSystemLockedError = self.build_operatingSystemLockedError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.operatingSystemLockedError.lock()
        checksum = self.operatingSystemLockedError.checksum

        for attributeName, forgedValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
                setattr(self.operatingSystemLockedError, attributeName, forgedValue)

        forgedDict = OperatingSystemLockedError(id=666, readOnly=False).to_dict()
        assert self.operatingSystemLockedError.set_target_from_instance(self.build_source()) == False
        assert self.operatingSystemLockedError.set_target_from_component(self.build_source()) == False
        assert self.operatingSystemLockedError.treat() == False
        assert self.operatingSystemLockedError.untreat() == False
        assert self.operatingSystemLockedError.update({"targetId": 666, "readOnly": False}) == False
        assert self.operatingSystemLockedError.from_dict(forgedDict) == False
        assert self.operatingSystemLockedError.from_json(json.dumps(forgedDict)) == False
        assert self.operatingSystemLockedError.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.operatingSystemLockedError.readOnly == True
        assert self.operatingSystemLockedError.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.operatingSystemLockedError.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemLockedError, attributeName, forgedValue)

        assert self.operatingSystemLockedError.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.operatingSystemLockedError.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.operatingSystemLockedError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.operatingSystemLockedError.from_bytes(badBytes) == False

        assert self.operatingSystemLockedError.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.operatingSystemLockedError.from_dict(self.operatingSystemLockedError.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.operatingSystemLockedError.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.operatingSystemLockedError.targetClassName = "A" * 100_000
        assert self.operatingSystemLockedError.isConform == True
        assert OperatingSystemLockedError.__init_from_bytes__(self.operatingSystemLockedError.to_bytes()) == self.operatingSystemLockedError

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.operatingSystemLockedError.lock()
        checksum = self.operatingSystemLockedError.checksum

        self.operatingSystemLockedError.extraData["audit"]["history"].append(3)
        self.operatingSystemLockedError.tags.append("forged")
        self.operatingSystemLockedError.to_dict()["extraData"]["forged"] = True
        self.operatingSystemLockedError.to_dict()["tags"].append("forged")
        assert self.operatingSystemLockedError.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.operatingSystemLockedError.to_dict()
        target = OperatingSystemLockedError(readOnly=False)
        checksum = target.checksum

        for key in [
            "stateName",
            "oldState",
            "newState",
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
            OperatingSystemLockedError.__init_from_dict__(self.operatingSystemLockedError.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedOperatingSystemLockedError = self.build_operatingSystemLockedError(readOnly=True)
        rebuilt = OperatingSystemLockedError.__init_from_json__(lockedOperatingSystemLockedError.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedOperatingSystemLockedError.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
