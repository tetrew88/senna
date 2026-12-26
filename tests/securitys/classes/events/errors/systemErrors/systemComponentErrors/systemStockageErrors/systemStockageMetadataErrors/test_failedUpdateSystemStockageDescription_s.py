"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageMetadataErrors.failedUpdateSystemStockageDescription import *

class Test_failedUpdateSystemStockageDescription_s(unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemStockageDescription

            attribute:
                failedUpdateSystemStockageDescription: class to test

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

    def build_failedUpdateSystemStockageDescription(self, readOnly: bool = False):
        return FailedUpdateSystemStockageDescription(
            id=1,
            metadataField="description",
            modifiedKeys=["description"],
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
            eventType="failedUpdateSystemStockageDescription",
            event="failed update system stockage description",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedUpdateSystemStockageDescription",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedUpdateSystemStockageDescription",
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
            self.failedUpdateSystemStockageDescription = self.build_failedUpdateSystemStockageDescription()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedUpdateSystemStockageDescription.lock()
        checksum = self.failedUpdateSystemStockageDescription.checksum

        for attributeName, forgedValue in [
            ("metadataField", "tags"),
            ("modifiedKeys", ["tags"]),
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
                setattr(self.failedUpdateSystemStockageDescription, attributeName, forgedValue)

        forgedDict = FailedUpdateSystemStockageDescription(id=666, readOnly=False).to_dict()
        assert self.failedUpdateSystemStockageDescription.set_target_from_instance(self.build_source()) == False
        assert self.failedUpdateSystemStockageDescription.set_target_from_component(self.build_source()) == False
        assert self.failedUpdateSystemStockageDescription.treat() == False
        assert self.failedUpdateSystemStockageDescription.untreat() == False
        assert self.failedUpdateSystemStockageDescription.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedUpdateSystemStockageDescription.from_dict(forgedDict) == False
        assert self.failedUpdateSystemStockageDescription.from_json(json.dumps(forgedDict)) == False
        assert self.failedUpdateSystemStockageDescription.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedUpdateSystemStockageDescription.readOnly == True
        assert self.failedUpdateSystemStockageDescription.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedUpdateSystemStockageDescription.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedUpdateSystemStockageDescription, attributeName, forgedValue)

        assert self.failedUpdateSystemStockageDescription.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedUpdateSystemStockageDescription.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedUpdateSystemStockageDescription.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedUpdateSystemStockageDescription.from_bytes(badBytes) == False

        assert self.failedUpdateSystemStockageDescription.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedUpdateSystemStockageDescription.from_dict(self.failedUpdateSystemStockageDescription.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedUpdateSystemStockageDescription.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedUpdateSystemStockageDescription.targetClassName = "A" * 100_000
        assert self.failedUpdateSystemStockageDescription.isConform == True
        assert FailedUpdateSystemStockageDescription.__init_from_bytes__(self.failedUpdateSystemStockageDescription.to_bytes()) == self.failedUpdateSystemStockageDescription

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedUpdateSystemStockageDescription.lock()
        checksum = self.failedUpdateSystemStockageDescription.checksum

        self.failedUpdateSystemStockageDescription.extraData["audit"]["history"].append(3)
        self.failedUpdateSystemStockageDescription.tags.append("forged")
        self.failedUpdateSystemStockageDescription.modifiedKeys.append("forged")
        self.failedUpdateSystemStockageDescription.to_dict()["extraData"]["forged"] = True
        self.failedUpdateSystemStockageDescription.to_dict()["tags"].append("forged")
        assert self.failedUpdateSystemStockageDescription.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedUpdateSystemStockageDescription.to_dict()
        target = FailedUpdateSystemStockageDescription(readOnly=False)
        checksum = target.checksum

        for key in [
            "metadataField",
            "modifiedKeys",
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
            FailedUpdateSystemStockageDescription.__init_from_dict__(self.failedUpdateSystemStockageDescription.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedUpdateSystemStockageDescription = self.build_failedUpdateSystemStockageDescription(readOnly=True)
        rebuilt = FailedUpdateSystemStockageDescription.__init_from_json__(lockedFailedUpdateSystemStockageDescription.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedUpdateSystemStockageDescription.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
