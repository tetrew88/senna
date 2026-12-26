"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageStorageErrors.failedLoadSystemStockage import *

class Test_failedLoadSystemStockage_s(unittest.TestCase):
    """
        security testing class of the FailedLoadSystemStockage

            attribute:
                failedLoadSystemStockage: class to test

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

    def build_failedLoadSystemStockage(self, readOnly: bool = False):
        return FailedLoadSystemStockage(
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
            eventType="failedLoadSystemStockage",
            event="failed load system stockage",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedLoadSystemStockage",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedLoadSystemStockage",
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
            self.failedLoadSystemStockage = self.build_failedLoadSystemStockage()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedLoadSystemStockage.lock()
        checksum = self.failedLoadSystemStockage.checksum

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
                setattr(self.failedLoadSystemStockage, attributeName, forgedValue)

        forgedDict = FailedLoadSystemStockage(id=666, readOnly=False).to_dict()
        assert self.failedLoadSystemStockage.set_target_from_instance(self.build_source()) == False
        assert self.failedLoadSystemStockage.set_target_from_component(self.build_source()) == False
        assert self.failedLoadSystemStockage.treat() == False
        assert self.failedLoadSystemStockage.untreat() == False
        assert self.failedLoadSystemStockage.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedLoadSystemStockage.from_dict(forgedDict) == False
        assert self.failedLoadSystemStockage.from_json(json.dumps(forgedDict)) == False
        assert self.failedLoadSystemStockage.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedLoadSystemStockage.readOnly == True
        assert self.failedLoadSystemStockage.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedLoadSystemStockage.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedLoadSystemStockage, attributeName, forgedValue)

        assert self.failedLoadSystemStockage.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedLoadSystemStockage.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedLoadSystemStockage.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedLoadSystemStockage.from_bytes(badBytes) == False

        assert self.failedLoadSystemStockage.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedLoadSystemStockage.from_dict(self.failedLoadSystemStockage.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedLoadSystemStockage.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedLoadSystemStockage.targetClassName = "A" * 100_000
        assert self.failedLoadSystemStockage.isConform == True
        assert FailedLoadSystemStockage.__init_from_bytes__(self.failedLoadSystemStockage.to_bytes()) == self.failedLoadSystemStockage

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedLoadSystemStockage.lock()
        checksum = self.failedLoadSystemStockage.checksum

        self.failedLoadSystemStockage.extraData["audit"]["history"].append(3)
        self.failedLoadSystemStockage.tags.append("forged")
        self.failedLoadSystemStockage.to_dict()["extraData"]["forged"] = True
        self.failedLoadSystemStockage.to_dict()["tags"].append("forged")
        assert self.failedLoadSystemStockage.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedLoadSystemStockage.to_dict()
        target = FailedLoadSystemStockage(readOnly=False)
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
            FailedLoadSystemStockage.__init_from_dict__(self.failedLoadSystemStockage.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedLoadSystemStockage = self.build_failedLoadSystemStockage(readOnly=True)
        rebuilt = FailedLoadSystemStockage.__init_from_json__(lockedFailedLoadSystemStockage.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedLoadSystemStockage.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
