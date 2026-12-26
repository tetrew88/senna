"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemStateErrors.operatingSystemActiveError import *

class Test_operatingSystemActiveError_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemActiveError

            attribute:
                operatingSystemActiveError: class to test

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

    def build_operatingSystemActiveError(self, readOnly: bool = False):
        return OperatingSystemActiveError(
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
            eventType="operatingSystemActiveError",
            event="operating system active error",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemActiveError",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemActiveError",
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
            self.operatingSystemActiveError = self.build_operatingSystemActiveError()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.operatingSystemActiveError.lock()
        checksum = self.operatingSystemActiveError.checksum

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
                setattr(self.operatingSystemActiveError, attributeName, forgedValue)

        forgedDict = OperatingSystemActiveError(id=666, readOnly=False).to_dict()
        assert self.operatingSystemActiveError.set_target_from_instance(self.build_source()) == False
        assert self.operatingSystemActiveError.set_target_from_component(self.build_source()) == False
        assert self.operatingSystemActiveError.treat() == False
        assert self.operatingSystemActiveError.untreat() == False
        assert self.operatingSystemActiveError.update({"targetId": 666, "readOnly": False}) == False
        assert self.operatingSystemActiveError.from_dict(forgedDict) == False
        assert self.operatingSystemActiveError.from_json(json.dumps(forgedDict)) == False
        assert self.operatingSystemActiveError.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.operatingSystemActiveError.readOnly == True
        assert self.operatingSystemActiveError.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.operatingSystemActiveError.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemActiveError, attributeName, forgedValue)

        assert self.operatingSystemActiveError.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.operatingSystemActiveError.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.operatingSystemActiveError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.operatingSystemActiveError.from_bytes(badBytes) == False

        assert self.operatingSystemActiveError.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.operatingSystemActiveError.from_dict(self.operatingSystemActiveError.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.operatingSystemActiveError.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.operatingSystemActiveError.targetClassName = "A" * 100_000
        assert self.operatingSystemActiveError.isConform == True
        assert OperatingSystemActiveError.__init_from_bytes__(self.operatingSystemActiveError.to_bytes()) == self.operatingSystemActiveError

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.operatingSystemActiveError.lock()
        checksum = self.operatingSystemActiveError.checksum

        self.operatingSystemActiveError.extraData["audit"]["history"].append(3)
        self.operatingSystemActiveError.tags.append("forged")
        self.operatingSystemActiveError.to_dict()["extraData"]["forged"] = True
        self.operatingSystemActiveError.to_dict()["tags"].append("forged")
        assert self.operatingSystemActiveError.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.operatingSystemActiveError.to_dict()
        target = OperatingSystemActiveError(readOnly=False)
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
            OperatingSystemActiveError.__init_from_dict__(self.operatingSystemActiveError.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedOperatingSystemActiveError = self.build_operatingSystemActiveError(readOnly=True)
        rebuilt = OperatingSystemActiveError.__init_from_json__(lockedOperatingSystemActiveError.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedOperatingSystemActiveError.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
