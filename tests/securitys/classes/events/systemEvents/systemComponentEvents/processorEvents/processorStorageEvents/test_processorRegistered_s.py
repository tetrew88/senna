"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorStorageEvents.processorRegistered import *

class Test_processorRegistered_s(unittest.TestCase):
    """
        security testing class of the ProcessorRegistered

            attribute:
                processorRegistered: class to test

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

    def build_processorRegistered(self, readOnly: bool = False):
        return ProcessorRegistered(
            id=1,
            storageName="test storage",
            storageAction="saved",
            targetProcessorCurrentFrequency=3600.0,
            targetProcessorUsagePercentage=12.5,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="processorRegistered",
            event="processor registered",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRegistered",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRegistered",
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
            self.processorRegistered = self.build_processorRegistered()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.processorRegistered.lock()
        checksum = self.processorRegistered.checksum

        for attributeName, forgedValue in [
            ("storageName", "new storage"),
            ("storageAction", "loaded"),
            ("targetProcessorCurrentFrequency", 4200.5),
            ("targetProcessorUsagePercentage", 95.5),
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
                setattr(self.processorRegistered, attributeName, forgedValue)

        forgedDict = ProcessorRegistered(id=666, readOnly=False).to_dict()
        assert self.processorRegistered.set_target_from_instance(self.build_source()) == False
        assert self.processorRegistered.set_target_from_component(self.build_source()) == False
        assert self.processorRegistered.treat() == False
        assert self.processorRegistered.untreat() == False
        assert self.processorRegistered.update({"targetId": 666, "readOnly": False}) == False
        assert self.processorRegistered.from_dict(forgedDict) == False
        assert self.processorRegistered.from_json(json.dumps(forgedDict)) == False
        assert self.processorRegistered.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.processorRegistered.readOnly == True
        assert self.processorRegistered.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.processorRegistered.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.processorRegistered, attributeName, forgedValue)

        assert self.processorRegistered.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.processorRegistered.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.processorRegistered.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.processorRegistered.from_bytes(badBytes) == False

        assert self.processorRegistered.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.processorRegistered.from_dict(self.processorRegistered.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.processorRegistered.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.processorRegistered.targetClassName = "A" * 100_000
        assert self.processorRegistered.isConform == True
        assert ProcessorRegistered.__init_from_bytes__(self.processorRegistered.to_bytes()) == self.processorRegistered

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.processorRegistered.lock()
        checksum = self.processorRegistered.checksum

        self.processorRegistered.extraData["audit"]["history"].append(3)
        self.processorRegistered.tags.append("forged")
        self.processorRegistered.to_dict()["extraData"]["forged"] = True
        self.processorRegistered.to_dict()["tags"].append("forged")
        assert self.processorRegistered.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.processorRegistered.to_dict()
        target = ProcessorRegistered(readOnly=False)
        checksum = target.checksum

        for key in [
            "storageName",
            "storageAction",
            "targetProcessorCurrentFrequency",
            "targetProcessorUsagePercentage",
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
            ProcessorRegistered.__init_from_dict__(self.processorRegistered.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedProcessorRegistered = self.build_processorRegistered(readOnly=True)
        rebuilt = ProcessorRegistered.__init_from_json__(lockedProcessorRegistered.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedProcessorRegistered.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
