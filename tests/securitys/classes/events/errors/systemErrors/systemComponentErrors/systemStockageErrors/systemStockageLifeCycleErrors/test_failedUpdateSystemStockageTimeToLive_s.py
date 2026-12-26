"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageLifeCycleErrors.failedUpdateSystemStockageTimeToLive import *

class Test_failedUpdateSystemStockageTimeToLive_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageTimeToLive

            attribute:
                failedUpdateSystemStockageTimeToLive: class to test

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

    def build_failedUpdateSystemStockageTimeToLive(self, readOnly: bool = False):
        return FailedUpdateSystemStockageTimeToLive(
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
            eventType="failedUpdateSystemStockageTimeToLive",
            event="failed update system stockage time to live",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageTimeToLive",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageTimeToLive",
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
            self.failedUpdateSystemStockageTimeToLive = self.build_failedUpdateSystemStockageTimeToLive()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUpdateSystemStockageTimeToLive.lock()
        checksum = self.failedUpdateSystemStockageTimeToLive.checksum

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
                setattr(self.failedUpdateSystemStockageTimeToLive, attributeName, forgedValue)

        forgedDict = FailedUpdateSystemStockageTimeToLive(id=666, readOnly=False).to_dict()
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_instance(self.build_source()) == False
        assert self.failedUpdateSystemStockageTimeToLive.set_target_from_component(self.build_source()) == False
        assert self.failedUpdateSystemStockageTimeToLive.treat() == False
        assert self.failedUpdateSystemStockageTimeToLive.untreat() == False
        assert self.failedUpdateSystemStockageTimeToLive.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUpdateSystemStockageTimeToLive.from_dict(forgedDict) == False
        assert self.failedUpdateSystemStockageTimeToLive.from_json(json.dumps(forgedDict)) == False
        assert self.failedUpdateSystemStockageTimeToLive.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUpdateSystemStockageTimeToLive.readOnly == True
        assert self.failedUpdateSystemStockageTimeToLive.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUpdateSystemStockageTimeToLive.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageTimeToLive, attributeName, forgedValue)

        assert self.failedUpdateSystemStockageTimeToLive.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUpdateSystemStockageTimeToLive.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUpdateSystemStockageTimeToLive.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUpdateSystemStockageTimeToLive.from_bytes(badBytes) == False

        assert self.failedUpdateSystemStockageTimeToLive.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUpdateSystemStockageTimeToLive.from_dict(self.failedUpdateSystemStockageTimeToLive.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUpdateSystemStockageTimeToLive.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUpdateSystemStockageTimeToLive.targetClassName = "A" * 100_000
        assert self.failedUpdateSystemStockageTimeToLive.isConform == True
        assert FailedUpdateSystemStockageTimeToLive.__init_from_bytes__(self.failedUpdateSystemStockageTimeToLive.to_bytes()) == self.failedUpdateSystemStockageTimeToLive

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUpdateSystemStockageTimeToLive.lock()
        checksum = self.failedUpdateSystemStockageTimeToLive.checksum

        self.failedUpdateSystemStockageTimeToLive.extraData["audit"]["history"].append(3)
        self.failedUpdateSystemStockageTimeToLive.tags.append("forged")
        self.failedUpdateSystemStockageTimeToLive.to_dict()["extraData"]["forged"] = True
        self.failedUpdateSystemStockageTimeToLive.to_dict()["tags"].append("forged")
        assert self.failedUpdateSystemStockageTimeToLive.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUpdateSystemStockageTimeToLive.to_dict()
        target = FailedUpdateSystemStockageTimeToLive(readOnly=False)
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
            FailedUpdateSystemStockageTimeToLive.__init_from_dict__(self.failedUpdateSystemStockageTimeToLive.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUpdateSystemStockageTimeToLive = self.build_failedUpdateSystemStockageTimeToLive(readOnly=True)
        rebuilt = FailedUpdateSystemStockageTimeToLive.__init_from_json__(lockedFailedUpdateSystemStockageTimeToLive.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUpdateSystemStockageTimeToLive.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
