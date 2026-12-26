"""extra import"""
import json
import unittest
from datetime import datetime
from pathlib import Path

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageComparisonErrors.incompatibleSystemStockageComparison import *

class Test_incompatibleSystemStockageComparison_s(unittest.TestCase):
    """
        security testing class of the IncompatibleSystemStockageComparison

            attribute:
                incompatibleSystemStockageComparison: class to test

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

    def build_incompatibleSystemStockageComparison(self, readOnly: bool = False):
        return IncompatibleSystemStockageComparison(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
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
            eventType="incompatibleSystemStockageComparison",
            event="incompatible system stockage comparison",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="IncompatibleSystemStockageComparison",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="IncompatibleSystemStockageComparison",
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
            self.incompatibleSystemStockageComparison = self.build_incompatibleSystemStockageComparison()

    def build_source(self):
        return SystemStockage(id=55, className="CustomSystemStockage", classId=12, classCode=0x120, folderPath=str(Path(__file__).parent), componentName="test disk", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.incompatibleSystemStockageComparison.lock()
        checksum = self.incompatibleSystemStockageComparison.checksum

        for attributeName, forgedValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
                setattr(self.incompatibleSystemStockageComparison, attributeName, forgedValue)

        forgedDict = IncompatibleSystemStockageComparison(id=666, readOnly=False).to_dict()
        assert self.incompatibleSystemStockageComparison.set_target_from_instance(self.build_source()) == False
        assert self.incompatibleSystemStockageComparison.set_target_from_component(self.build_source()) == False
        assert self.incompatibleSystemStockageComparison.treat() == False
        assert self.incompatibleSystemStockageComparison.untreat() == False
        assert self.incompatibleSystemStockageComparison.update({"targetId": 666, "readOnly": False}) == False
        assert self.incompatibleSystemStockageComparison.from_dict(forgedDict) == False
        assert self.incompatibleSystemStockageComparison.from_json(json.dumps(forgedDict)) == False
        assert self.incompatibleSystemStockageComparison.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.incompatibleSystemStockageComparison.readOnly == True
        assert self.incompatibleSystemStockageComparison.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.incompatibleSystemStockageComparison.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.incompatibleSystemStockageComparison, attributeName, forgedValue)

        assert self.incompatibleSystemStockageComparison.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.incompatibleSystemStockageComparison.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.incompatibleSystemStockageComparison.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.incompatibleSystemStockageComparison.from_bytes(badBytes) == False

        assert self.incompatibleSystemStockageComparison.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.incompatibleSystemStockageComparison.from_dict(self.incompatibleSystemStockageComparison.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.incompatibleSystemStockageComparison.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.incompatibleSystemStockageComparison.targetClassName = "A" * 100_000
        assert self.incompatibleSystemStockageComparison.isConform == True
        assert IncompatibleSystemStockageComparison.__init_from_bytes__(self.incompatibleSystemStockageComparison.to_bytes()) == self.incompatibleSystemStockageComparison

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.incompatibleSystemStockageComparison.lock()
        checksum = self.incompatibleSystemStockageComparison.checksum

        self.incompatibleSystemStockageComparison.extraData["audit"]["history"].append(3)
        self.incompatibleSystemStockageComparison.tags.append("forged")
        self.incompatibleSystemStockageComparison.to_dict()["extraData"]["forged"] = True
        self.incompatibleSystemStockageComparison.to_dict()["tags"].append("forged")
        assert self.incompatibleSystemStockageComparison.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.incompatibleSystemStockageComparison.to_dict()
        target = IncompatibleSystemStockageComparison(readOnly=False)
        checksum = target.checksum

        for key in [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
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
            IncompatibleSystemStockageComparison.__init_from_dict__(self.incompatibleSystemStockageComparison.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedIncompatibleSystemStockageComparison = self.build_incompatibleSystemStockageComparison(readOnly=True)
        rebuilt = IncompatibleSystemStockageComparison.__init_from_json__(lockedIncompatibleSystemStockageComparison.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedIncompatibleSystemStockageComparison.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
