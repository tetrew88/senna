"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *

class Test_ramDescriptionUpdated_s(unittest.TestCase):
    """
        security testing class of the RamDescriptionUpdated

            attribute:
                ramDescriptionUpdated: class to test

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

    def build_ramDescriptionUpdated(self, readOnly: bool = False):
        return RamDescriptionUpdated(
            id=1,
            modifiedKeys=["description"],
            metadataField="description",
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
            eventType="ramDescriptionUpdated",
            event="ram description updated",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="RamDescriptionUpdated",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="RamDescriptionUpdated",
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
            self.ramDescriptionUpdated = self.build_ramDescriptionUpdated()

    def build_source(self):
        return Ram(id=55, className="CustomRam", classId=12, classCode=0x120, componentName="test ram", stockageTotalMemory=1000, stockageUsedMemory=950, stockageAvailableMemory=50, stockageUsagePercentage=95.0, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.ramDescriptionUpdated.lock()
        checksum = self.ramDescriptionUpdated.checksum

        for attributeName, forgedValue in [
            ("modifiedKeys", ["tags"]),
            ("metadataField", "tags"),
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
                setattr(self.ramDescriptionUpdated, attributeName, forgedValue)

        forgedDict = RamDescriptionUpdated(id=666, readOnly=False).to_dict()
        assert self.ramDescriptionUpdated.set_target_from_instance(self.build_source()) == False
        assert self.ramDescriptionUpdated.set_target_from_component(self.build_source()) == False
        assert self.ramDescriptionUpdated.treat() == False
        assert self.ramDescriptionUpdated.untreat() == False
        assert self.ramDescriptionUpdated.update({"targetId": 666, "readOnly": False}) == False
        assert self.ramDescriptionUpdated.from_dict(forgedDict) == False
        assert self.ramDescriptionUpdated.from_json(json.dumps(forgedDict)) == False
        assert self.ramDescriptionUpdated.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.ramDescriptionUpdated.readOnly == True
        assert self.ramDescriptionUpdated.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.ramDescriptionUpdated.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.ramDescriptionUpdated, attributeName, forgedValue)

        assert self.ramDescriptionUpdated.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.ramDescriptionUpdated.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.ramDescriptionUpdated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.ramDescriptionUpdated.from_bytes(badBytes) == False

        assert self.ramDescriptionUpdated.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.ramDescriptionUpdated.from_dict(self.ramDescriptionUpdated.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.ramDescriptionUpdated.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.ramDescriptionUpdated.targetClassName = "A" * 100_000
        assert self.ramDescriptionUpdated.isConform == True
        assert RamDescriptionUpdated.__init_from_bytes__(self.ramDescriptionUpdated.to_bytes()) == self.ramDescriptionUpdated

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.ramDescriptionUpdated.lock()
        checksum = self.ramDescriptionUpdated.checksum

        self.ramDescriptionUpdated.extraData["audit"]["history"].append(3)
        self.ramDescriptionUpdated.tags.append("forged")
        self.ramDescriptionUpdated.modifiedKeys.append("forged")
        self.ramDescriptionUpdated.to_dict()["extraData"]["forged"] = True
        self.ramDescriptionUpdated.to_dict()["tags"].append("forged")
        assert self.ramDescriptionUpdated.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.ramDescriptionUpdated.to_dict()
        target = RamDescriptionUpdated(readOnly=False)
        checksum = target.checksum

        for key in [
            "modifiedKeys",
            "metadataField",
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
            RamDescriptionUpdated.__init_from_dict__(self.ramDescriptionUpdated.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedRamDescriptionUpdated = self.build_ramDescriptionUpdated(readOnly=True)
        rebuilt = RamDescriptionUpdated.__init_from_json__(lockedRamDescriptionUpdated.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedRamDescriptionUpdated.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
