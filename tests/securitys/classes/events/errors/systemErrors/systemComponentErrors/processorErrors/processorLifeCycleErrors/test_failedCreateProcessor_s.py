"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorLifeCycleErrors.failedCreateProcessor import *

class Test_failedCreateProcessor_s(unittest.TestCase):
    """
        security testing class of the FailedCreateProcessor

            attribute:
                failedCreateProcessor: class to test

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

    def build_failedCreateProcessor(self, readOnly: bool = False):
        return FailedCreateProcessor(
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
            eventType="failedCreateProcessor",
            event="failed create processor",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedCreateProcessor",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedCreateProcessor",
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
            self.failedCreateProcessor = self.build_failedCreateProcessor()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedCreateProcessor.lock()
        checksum = self.failedCreateProcessor.checksum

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
                setattr(self.failedCreateProcessor, attributeName, forgedValue)

        forgedDict = FailedCreateProcessor(id=666, readOnly=False).to_dict()
        assert self.failedCreateProcessor.set_target_from_instance(self.build_source()) == False
        assert self.failedCreateProcessor.set_target_from_component(self.build_source()) == False
        assert self.failedCreateProcessor.treat() == False
        assert self.failedCreateProcessor.untreat() == False
        assert self.failedCreateProcessor.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedCreateProcessor.from_dict(forgedDict) == False
        assert self.failedCreateProcessor.from_json(json.dumps(forgedDict)) == False
        assert self.failedCreateProcessor.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedCreateProcessor.readOnly == True
        assert self.failedCreateProcessor.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedCreateProcessor.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedCreateProcessor, attributeName, forgedValue)

        assert self.failedCreateProcessor.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedCreateProcessor.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedCreateProcessor.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedCreateProcessor.from_bytes(badBytes) == False

        assert self.failedCreateProcessor.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedCreateProcessor.from_dict(self.failedCreateProcessor.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedCreateProcessor.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedCreateProcessor.targetClassName = "A" * 100_000
        assert self.failedCreateProcessor.isConform == True
        assert FailedCreateProcessor.__init_from_bytes__(self.failedCreateProcessor.to_bytes()) == self.failedCreateProcessor

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedCreateProcessor.lock()
        checksum = self.failedCreateProcessor.checksum

        self.failedCreateProcessor.extraData["audit"]["history"].append(3)
        self.failedCreateProcessor.tags.append("forged")
        self.failedCreateProcessor.to_dict()["extraData"]["forged"] = True
        self.failedCreateProcessor.to_dict()["tags"].append("forged")
        assert self.failedCreateProcessor.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedCreateProcessor.to_dict()
        target = FailedCreateProcessor(readOnly=False)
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
            FailedCreateProcessor.__init_from_dict__(self.failedCreateProcessor.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedCreateProcessor = self.build_failedCreateProcessor(readOnly=True)
        rebuilt = FailedCreateProcessor.__init_from_json__(lockedFailedCreateProcessor.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedCreateProcessor.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
