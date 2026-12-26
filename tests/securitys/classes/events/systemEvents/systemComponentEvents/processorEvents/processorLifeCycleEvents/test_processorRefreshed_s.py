"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorLifeCycleEvents.processorRefreshed import *

class Test_processorRefreshed_s(unittest.TestCase):
    """
        security testing class of the ProcessorRefreshed

            attribute:
                processorRefreshed: class to test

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

    def build_processorRefreshed(self, readOnly: bool = False):
        return ProcessorRefreshed(
            id=1,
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
            eventType="processorRefreshed",
            event="processor refreshed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorRefreshed",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorRefreshed",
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
            self.processorRefreshed = self.build_processorRefreshed()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.processorRefreshed.lock()
        checksum = self.processorRefreshed.checksum

        for attributeName, forgedValue in [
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
                setattr(self.processorRefreshed, attributeName, forgedValue)

        forgedDict = ProcessorRefreshed(id=666, readOnly=False).to_dict()
        assert self.processorRefreshed.set_target_from_instance(self.build_source()) == False
        assert self.processorRefreshed.set_target_from_component(self.build_source()) == False
        assert self.processorRefreshed.treat() == False
        assert self.processorRefreshed.untreat() == False
        assert self.processorRefreshed.update({"targetId": 666, "readOnly": False}) == False
        assert self.processorRefreshed.from_dict(forgedDict) == False
        assert self.processorRefreshed.from_json(json.dumps(forgedDict)) == False
        assert self.processorRefreshed.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.processorRefreshed.readOnly == True
        assert self.processorRefreshed.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.processorRefreshed.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.processorRefreshed, attributeName, forgedValue)

        assert self.processorRefreshed.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.processorRefreshed.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.processorRefreshed.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.processorRefreshed.from_bytes(badBytes) == False

        assert self.processorRefreshed.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.processorRefreshed.from_dict(self.processorRefreshed.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.processorRefreshed.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.processorRefreshed.targetClassName = "A" * 100_000
        assert self.processorRefreshed.isConform == True
        assert ProcessorRefreshed.__init_from_bytes__(self.processorRefreshed.to_bytes()) == self.processorRefreshed

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.processorRefreshed.lock()
        checksum = self.processorRefreshed.checksum

        self.processorRefreshed.extraData["audit"]["history"].append(3)
        self.processorRefreshed.tags.append("forged")
        self.processorRefreshed.to_dict()["extraData"]["forged"] = True
        self.processorRefreshed.to_dict()["tags"].append("forged")
        assert self.processorRefreshed.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.processorRefreshed.to_dict()
        target = ProcessorRefreshed(readOnly=False)
        checksum = target.checksum

        for key in [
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
            ProcessorRefreshed.__init_from_dict__(self.processorRefreshed.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedProcessorRefreshed = self.build_processorRefreshed(readOnly=True)
        rebuilt = ProcessorRefreshed.__init_from_json__(lockedProcessorRefreshed.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedProcessorRefreshed.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
