"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageTagsEvents.systemStockageTagRemoved import *

class Test_systemStockageTagRemoved_s(unittest.TestCase):
    """
        security testing class of the SystemStockageTagRemoved

            attribute:
                systemStockageTagRemoved: class to test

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

    def build_systemStockageTagRemoved(self, readOnly: bool = False):
        return SystemStockageTagRemoved(
            id=1,
            targetTag="office",
            tagAction="added",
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
            eventType="systemStockageTagRemoved",
            event="system stockage tag removed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemStockageTagRemoved",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemStockageTagRemoved",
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
            self.systemStockageTagRemoved = self.build_systemStockageTagRemoved()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemStockageTagRemoved.lock()
        checksum = self.systemStockageTagRemoved.checksum

        for attributeName, forgedValue in [
            ("targetTag", "home"),
            ("tagAction", "removed"),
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
                setattr(self.systemStockageTagRemoved, attributeName, forgedValue)

        forgedDict = SystemStockageTagRemoved(id=666, readOnly=False).to_dict()
        assert self.systemStockageTagRemoved.set_target_from_instance(self.build_source()) == False
        assert self.systemStockageTagRemoved.set_target_from_component(self.build_source()) == False
        assert self.systemStockageTagRemoved.treat() == False
        assert self.systemStockageTagRemoved.untreat() == False
        assert self.systemStockageTagRemoved.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemStockageTagRemoved.from_dict(forgedDict) == False
        assert self.systemStockageTagRemoved.from_json(json.dumps(forgedDict)) == False
        assert self.systemStockageTagRemoved.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemStockageTagRemoved.readOnly == True
        assert self.systemStockageTagRemoved.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemStockageTagRemoved.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemStockageTagRemoved, attributeName, forgedValue)

        assert self.systemStockageTagRemoved.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemStockageTagRemoved.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemStockageTagRemoved.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemStockageTagRemoved.from_bytes(badBytes) == False

        assert self.systemStockageTagRemoved.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemStockageTagRemoved.from_dict(self.systemStockageTagRemoved.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemStockageTagRemoved.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemStockageTagRemoved.targetClassName = "A" * 100_000
        assert self.systemStockageTagRemoved.isConform == True
        assert SystemStockageTagRemoved.__init_from_bytes__(self.systemStockageTagRemoved.to_bytes()) == self.systemStockageTagRemoved

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemStockageTagRemoved.lock()
        checksum = self.systemStockageTagRemoved.checksum

        self.systemStockageTagRemoved.extraData["audit"]["history"].append(3)
        self.systemStockageTagRemoved.tags.append("forged")
        self.systemStockageTagRemoved.to_dict()["extraData"]["forged"] = True
        self.systemStockageTagRemoved.to_dict()["tags"].append("forged")
        assert self.systemStockageTagRemoved.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemStockageTagRemoved.to_dict()
        target = SystemStockageTagRemoved(readOnly=False)
        checksum = target.checksum

        for key in [
            "targetTag",
            "tagAction",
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
            SystemStockageTagRemoved.__init_from_dict__(self.systemStockageTagRemoved.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemStockageTagRemoved = self.build_systemStockageTagRemoved(readOnly=True)
        rebuilt = SystemStockageTagRemoved.__init_from_json__(lockedSystemStockageTagRemoved.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemStockageTagRemoved.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
