"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramEvent import *

class Test_ramEvent_s(unittest.TestCase):
    """
        security testing class of the RamEvent

            attribute:
                ramEvent: class to test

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

    def build_ramEvent(self, readOnly: bool = False):
        return RamEvent(
            id=1,
            targetFolderPath="data/disk",
            targetFolderName="disk",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetStockageTotalMemory=1000,
            targetStockageAvailableMemory=750,
            targetStockageUsagePercentage=25.0,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="ramEvent",
            event="ram event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamEvent",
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
            self.ramEvent = self.build_ramEvent()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.ramEvent.lock()
        checksum = self.ramEvent.checksum

        for attributeName, forgedValue in [
            ("targetFolderPath", "data/new"),
            ("targetFolderName", "new"),
            ("targetFolderSize", 200),
            ("targetFolderFileCount", 13),
            ("targetStockageTotalMemory", 2000),
            ("targetStockageAvailableMemory", 100),
            ("targetStockageUsagePercentage", 95.5),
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
                setattr(self.ramEvent, attributeName, forgedValue)

        forgedDict = RamEvent(id=666, readOnly=False).to_dict()
        assert self.ramEvent.set_target_from_instance(self.build_source()) == False
        assert self.ramEvent.set_target_from_component(self.build_source()) == False
        assert self.ramEvent.treat() == False
        assert self.ramEvent.untreat() == False
        assert self.ramEvent.update({"targetId": 666, "readOnly": False}) == False
        assert self.ramEvent.from_dict(forgedDict) == False
        assert self.ramEvent.from_json(json.dumps(forgedDict)) == False
        assert self.ramEvent.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.ramEvent.readOnly == True
        assert self.ramEvent.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.ramEvent.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.ramEvent, attributeName, forgedValue)

        assert self.ramEvent.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.ramEvent.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.ramEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.ramEvent.from_bytes(badBytes) == False

        assert self.ramEvent.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.ramEvent.from_dict(self.ramEvent.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.ramEvent.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.ramEvent.targetClassName = "A" * 100_000
        assert self.ramEvent.isConform == True
        assert RamEvent.__init_from_bytes__(self.ramEvent.to_bytes()) == self.ramEvent

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.ramEvent.lock()
        checksum = self.ramEvent.checksum

        self.ramEvent.extraData["audit"]["history"].append(3)
        self.ramEvent.tags.append("forged")
        self.ramEvent.to_dict()["extraData"]["forged"] = True
        self.ramEvent.to_dict()["tags"].append("forged")
        assert self.ramEvent.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.ramEvent.to_dict()
        target = RamEvent(readOnly=False)
        checksum = target.checksum

        for key in [
            "targetFolderPath",
            "targetFolderName",
            "targetFolderSize",
            "targetFolderFileCount",
            "targetStockageTotalMemory",
            "targetStockageAvailableMemory",
            "targetStockageUsagePercentage",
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
            RamEvent.__init_from_dict__(self.ramEvent.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedRamEvent = self.build_ramEvent(readOnly=True)
        rebuilt = RamEvent.__init_from_json__(lockedRamEvent.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedRamEvent.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
