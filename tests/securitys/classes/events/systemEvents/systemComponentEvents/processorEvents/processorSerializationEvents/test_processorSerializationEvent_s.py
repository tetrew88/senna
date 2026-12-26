"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorSerializationEvents.processorSerializationEvent import *

class Test_processorSerializationEvent_s(unittest.TestCase):
    """
        security testing class of the ProcessorSerializationEvent

            attribute:
                processorSerializationEvent: class to test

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

    def build_processorSerializationEvent(self, readOnly: bool = False):
        return ProcessorSerializationEvent(
            id=1,
            serializationFormat="json",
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
            eventType="processorSerializationEvent",
            event="processor serialization event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="ProcessorSerializationEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="ProcessorSerializationEvent",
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
            self.processorSerializationEvent = self.build_processorSerializationEvent()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.processorSerializationEvent.lock()
        checksum = self.processorSerializationEvent.checksum

        for attributeName, forgedValue in [
            ("serializationFormat", "bytes"),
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
                setattr(self.processorSerializationEvent, attributeName, forgedValue)

        forgedDict = ProcessorSerializationEvent(id=666, readOnly=False).to_dict()
        assert self.processorSerializationEvent.set_target_from_instance(self.build_source()) == False
        assert self.processorSerializationEvent.set_target_from_component(self.build_source()) == False
        assert self.processorSerializationEvent.treat() == False
        assert self.processorSerializationEvent.untreat() == False
        assert self.processorSerializationEvent.update({"targetId": 666, "readOnly": False}) == False
        assert self.processorSerializationEvent.from_dict(forgedDict) == False
        assert self.processorSerializationEvent.from_json(json.dumps(forgedDict)) == False
        assert self.processorSerializationEvent.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.processorSerializationEvent.readOnly == True
        assert self.processorSerializationEvent.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.processorSerializationEvent.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.processorSerializationEvent, attributeName, forgedValue)

        assert self.processorSerializationEvent.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.processorSerializationEvent.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.processorSerializationEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.processorSerializationEvent.from_bytes(badBytes) == False

        assert self.processorSerializationEvent.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.processorSerializationEvent.from_dict(self.processorSerializationEvent.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.processorSerializationEvent.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.processorSerializationEvent.targetClassName = "A" * 100_000
        assert self.processorSerializationEvent.isConform == True
        assert ProcessorSerializationEvent.__init_from_bytes__(self.processorSerializationEvent.to_bytes()) == self.processorSerializationEvent

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.processorSerializationEvent.lock()
        checksum = self.processorSerializationEvent.checksum

        self.processorSerializationEvent.extraData["audit"]["history"].append(3)
        self.processorSerializationEvent.tags.append("forged")
        self.processorSerializationEvent.to_dict()["extraData"]["forged"] = True
        self.processorSerializationEvent.to_dict()["tags"].append("forged")
        assert self.processorSerializationEvent.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.processorSerializationEvent.to_dict()
        target = ProcessorSerializationEvent(readOnly=False)
        checksum = target.checksum

        for key in [
            "serializationFormat",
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
            ProcessorSerializationEvent.__init_from_dict__(self.processorSerializationEvent.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedProcessorSerializationEvent = self.build_processorSerializationEvent(readOnly=True)
        rebuilt = ProcessorSerializationEvent.__init_from_json__(lockedProcessorSerializationEvent.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedProcessorSerializationEvent.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
