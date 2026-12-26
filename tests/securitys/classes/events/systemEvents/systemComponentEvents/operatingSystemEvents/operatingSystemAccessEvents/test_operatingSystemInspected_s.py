"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemAccessEvents.operatingSystemInspected import *

class Test_operatingSystemInspected_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemInspected

            attribute:
                operatingSystemInspected: class to test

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

    def build_operatingSystemInspected(self, readOnly: bool = False):
        return OperatingSystemInspected(
            id=1,
            accessorName="test user",
            accessType="read",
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
            eventType="operatingSystemInspected",
            event="operating system inspected",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="OperatingSystemInspected",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="OperatingSystemInspected",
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
            self.operatingSystemInspected = self.build_operatingSystemInspected()

    def build_source(self):
        return OperatingSystem(id=55, className="CustomOperatingSystem", classId=12, classCode=0x120, componentName="Windows", operatingSystemRelease="11", operatingSystemVersion="10.0.26100", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.operatingSystemInspected.lock()
        checksum = self.operatingSystemInspected.checksum

        for attributeName, forgedValue in [
            ("accessorName", "new user"),
            ("accessType", "write"),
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
                setattr(self.operatingSystemInspected, attributeName, forgedValue)

        forgedDict = OperatingSystemInspected(id=666, readOnly=False).to_dict()
        assert self.operatingSystemInspected.set_target_from_instance(self.build_source()) == False
        assert self.operatingSystemInspected.set_target_from_component(self.build_source()) == False
        assert self.operatingSystemInspected.treat() == False
        assert self.operatingSystemInspected.untreat() == False
        assert self.operatingSystemInspected.update({"targetId": 666, "readOnly": False}) == False
        assert self.operatingSystemInspected.from_dict(forgedDict) == False
        assert self.operatingSystemInspected.from_json(json.dumps(forgedDict)) == False
        assert self.operatingSystemInspected.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.operatingSystemInspected.readOnly == True
        assert self.operatingSystemInspected.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.operatingSystemInspected.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.operatingSystemInspected, attributeName, forgedValue)

        assert self.operatingSystemInspected.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.operatingSystemInspected.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.operatingSystemInspected.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.operatingSystemInspected.from_bytes(badBytes) == False

        assert self.operatingSystemInspected.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.operatingSystemInspected.from_dict(self.operatingSystemInspected.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.operatingSystemInspected.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.operatingSystemInspected.targetClassName = "A" * 100_000
        assert self.operatingSystemInspected.isConform == True
        assert OperatingSystemInspected.__init_from_bytes__(self.operatingSystemInspected.to_bytes()) == self.operatingSystemInspected

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.operatingSystemInspected.lock()
        checksum = self.operatingSystemInspected.checksum

        self.operatingSystemInspected.extraData["audit"]["history"].append(3)
        self.operatingSystemInspected.tags.append("forged")
        self.operatingSystemInspected.to_dict()["extraData"]["forged"] = True
        self.operatingSystemInspected.to_dict()["tags"].append("forged")
        assert self.operatingSystemInspected.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.operatingSystemInspected.to_dict()
        target = OperatingSystemInspected(readOnly=False)
        checksum = target.checksum

        for key in [
            "accessorName",
            "accessType",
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
            OperatingSystemInspected.__init_from_dict__(self.operatingSystemInspected.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedOperatingSystemInspected = self.build_operatingSystemInspected(readOnly=True)
        rebuilt = OperatingSystemInspected.__init_from_json__(lockedOperatingSystemInspected.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedOperatingSystemInspected.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
