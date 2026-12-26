"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramStorageEvents.ramLoaded import *

class Test_ramLoaded_s(unittest.TestCase):
    """
        security testing class of the RamLoaded

            attribute:
                ramLoaded: class to test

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

    def build_ramLoaded(self, readOnly: bool = False):
        return RamLoaded(
            id=1,
            storageName="test storage",
            storageAction="saved",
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
            eventType="ramLoaded",
            event="ram loaded",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamLoaded",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamLoaded",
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
            self.ramLoaded = self.build_ramLoaded()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.ramLoaded.lock()
        checksum = self.ramLoaded.checksum

        for attributeName, forgedValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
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
                setattr(self.ramLoaded, attributeName, forgedValue)

        forgedDict = RamLoaded(id=666, readOnly=False).to_dict()
        assert self.ramLoaded.set_target_from_instance(self.build_source()) == False
        assert self.ramLoaded.set_target_from_component(self.build_source()) == False
        assert self.ramLoaded.treat() == False
        assert self.ramLoaded.untreat() == False
        assert self.ramLoaded.update({"targetId": 666, "readOnly": False}) == False
        assert self.ramLoaded.from_dict(forgedDict) == False
        assert self.ramLoaded.from_json(json.dumps(forgedDict)) == False
        assert self.ramLoaded.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.ramLoaded.readOnly == True
        assert self.ramLoaded.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.ramLoaded.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.ramLoaded, attributeName, forgedValue)

        assert self.ramLoaded.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.ramLoaded.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.ramLoaded.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.ramLoaded.from_bytes(badBytes) == False

        assert self.ramLoaded.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.ramLoaded.from_dict(self.ramLoaded.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.ramLoaded.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.ramLoaded.targetClassName = "A" * 100_000
        assert self.ramLoaded.isConform == True
        assert RamLoaded.__init_from_bytes__(self.ramLoaded.to_bytes()) == self.ramLoaded

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.ramLoaded.lock()
        checksum = self.ramLoaded.checksum

        self.ramLoaded.extraData["audit"]["history"].append(3)
        self.ramLoaded.tags.append("forged")
        self.ramLoaded.to_dict()["extraData"]["forged"] = True
        self.ramLoaded.to_dict()["tags"].append("forged")
        assert self.ramLoaded.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.ramLoaded.to_dict()
        target = RamLoaded(readOnly=False)
        checksum = target.checksum

        for key in [
            "storageName",
            "storageAction",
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
            RamLoaded.__init_from_dict__(self.ramLoaded.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedRamLoaded = self.build_ramLoaded(readOnly=True)
        rebuilt = RamLoaded.__init_from_json__(lockedRamLoaded.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedRamLoaded.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
