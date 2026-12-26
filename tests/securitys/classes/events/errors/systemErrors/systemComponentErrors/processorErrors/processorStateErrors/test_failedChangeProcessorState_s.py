"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.processorErrors.processorStateErrors.failedChangeProcessorState import *

class Test_failedChangeProcessorState_s(unittest.TestCase):
    """
        security testing class of the FailedChangeProcessorState

            attribute:
                failedChangeProcessorState: class to test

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

    def build_failedChangeProcessorState(self, readOnly: bool = False):
        return FailedChangeProcessorState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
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
            eventType="failedChangeProcessorState",
            event="failed change processor state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeProcessorState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeProcessorState",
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
            self.failedChangeProcessorState = self.build_failedChangeProcessorState()

    def build_source(self):
        return Processor(id=55, className="CustomProcessor", classId=12, classCode=0x120, componentName="test processor", processorCurrentFrequency=3600.0, processorUsagePercentage=95.5, systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedChangeProcessorState.lock()
        checksum = self.failedChangeProcessorState.checksum

        for attributeName, forgedValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
                setattr(self.failedChangeProcessorState, attributeName, forgedValue)

        forgedDict = FailedChangeProcessorState(id=666, readOnly=False).to_dict()
        assert self.failedChangeProcessorState.set_target_from_instance(self.build_source()) == False
        assert self.failedChangeProcessorState.set_target_from_component(self.build_source()) == False
        assert self.failedChangeProcessorState.treat() == False
        assert self.failedChangeProcessorState.untreat() == False
        assert self.failedChangeProcessorState.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedChangeProcessorState.from_dict(forgedDict) == False
        assert self.failedChangeProcessorState.from_json(json.dumps(forgedDict)) == False
        assert self.failedChangeProcessorState.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedChangeProcessorState.readOnly == True
        assert self.failedChangeProcessorState.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedChangeProcessorState.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeProcessorState, attributeName, forgedValue)

        assert self.failedChangeProcessorState.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedChangeProcessorState.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedChangeProcessorState.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedChangeProcessorState.from_bytes(badBytes) == False

        assert self.failedChangeProcessorState.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedChangeProcessorState.from_dict(self.failedChangeProcessorState.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedChangeProcessorState.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedChangeProcessorState.targetClassName = "A" * 100_000
        assert self.failedChangeProcessorState.isConform == True
        assert FailedChangeProcessorState.__init_from_bytes__(self.failedChangeProcessorState.to_bytes()) == self.failedChangeProcessorState

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedChangeProcessorState.lock()
        checksum = self.failedChangeProcessorState.checksum

        self.failedChangeProcessorState.extraData["audit"]["history"].append(3)
        self.failedChangeProcessorState.tags.append("forged")
        self.failedChangeProcessorState.to_dict()["extraData"]["forged"] = True
        self.failedChangeProcessorState.to_dict()["tags"].append("forged")
        assert self.failedChangeProcessorState.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedChangeProcessorState.to_dict()
        target = FailedChangeProcessorState(readOnly=False)
        checksum = target.checksum

        for key in [
            "stateName",
            "oldState",
            "newState",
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
            FailedChangeProcessorState.__init_from_dict__(self.failedChangeProcessorState.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedChangeProcessorState = self.build_failedChangeProcessorState(readOnly=True)
        rebuilt = FailedChangeProcessorState.__init_from_json__(lockedFailedChangeProcessorState.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedChangeProcessorState.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
