"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *

class Test_ramTimeToLiveUpdated_s(unittest.TestCase):
    """
        security testing class of the RamTimeToLiveUpdated

            attribute:
                ramTimeToLiveUpdated: class to test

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

    def build_ramTimeToLiveUpdated(self, readOnly: bool = False):
        return RamTimeToLiveUpdated(
            id=1,
            oldTimeToLive=10,
            newTimeToLive=30,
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
            eventType="ramTimeToLiveUpdated",
            event="ram time to live updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamTimeToLiveUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamTimeToLiveUpdated",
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
            self.ramTimeToLiveUpdated = self.build_ramTimeToLiveUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.ramTimeToLiveUpdated.lock()
        checksum = self.ramTimeToLiveUpdated.checksum

        for attributeName, forgedValue in [
            ("oldTimeToLive", 20),
            ("newTimeToLive", 40),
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
                setattr(self.ramTimeToLiveUpdated, attributeName, forgedValue)

        forgedDict = RamTimeToLiveUpdated(id=666, readOnly=False).to_dict()
        assert self.ramTimeToLiveUpdated.set_target_from_instance(self.build_source()) == False
        assert self.ramTimeToLiveUpdated.set_target_from_component(self.build_source()) == False
        assert self.ramTimeToLiveUpdated.treat() == False
        assert self.ramTimeToLiveUpdated.untreat() == False
        assert self.ramTimeToLiveUpdated.update({"targetId": 666, "readOnly": False}) == False
        assert self.ramTimeToLiveUpdated.from_dict(forgedDict) == False
        assert self.ramTimeToLiveUpdated.from_json(json.dumps(forgedDict)) == False
        assert self.ramTimeToLiveUpdated.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.ramTimeToLiveUpdated.readOnly == True
        assert self.ramTimeToLiveUpdated.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.ramTimeToLiveUpdated.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.ramTimeToLiveUpdated, attributeName, forgedValue)

        assert self.ramTimeToLiveUpdated.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.ramTimeToLiveUpdated.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.ramTimeToLiveUpdated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.ramTimeToLiveUpdated.from_bytes(badBytes) == False

        assert self.ramTimeToLiveUpdated.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.ramTimeToLiveUpdated.from_dict(self.ramTimeToLiveUpdated.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.ramTimeToLiveUpdated.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.ramTimeToLiveUpdated.targetClassName = "A" * 100_000
        assert self.ramTimeToLiveUpdated.isConform == True
        assert RamTimeToLiveUpdated.__init_from_bytes__(self.ramTimeToLiveUpdated.to_bytes()) == self.ramTimeToLiveUpdated

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.ramTimeToLiveUpdated.lock()
        checksum = self.ramTimeToLiveUpdated.checksum

        self.ramTimeToLiveUpdated.extraData["audit"]["history"].append(3)
        self.ramTimeToLiveUpdated.tags.append("forged")
        self.ramTimeToLiveUpdated.to_dict()["extraData"]["forged"] = True
        self.ramTimeToLiveUpdated.to_dict()["tags"].append("forged")
        assert self.ramTimeToLiveUpdated.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.ramTimeToLiveUpdated.to_dict()
        target = RamTimeToLiveUpdated(readOnly=False)
        checksum = target.checksum

        for key in [
            "oldTimeToLive",
            "newTimeToLive",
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
            RamTimeToLiveUpdated.__init_from_dict__(self.ramTimeToLiveUpdated.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedRamTimeToLiveUpdated = self.build_ramTimeToLiveUpdated(readOnly=True)
        rebuilt = RamTimeToLiveUpdated.__init_from_json__(lockedRamTimeToLiveUpdated.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedRamTimeToLiveUpdated.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
