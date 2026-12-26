"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedChangeSystemState import *

class Test_failedChangeSystemState_s(unittest.TestCase):
    """
        security testing class of the FailedChangeSystemState

            attribute:
                failedChangeSystemState: class to test

            test scenarios:
                readonly_bypass_attempts
                protected_attributes_tampering
                malicious_and_corrupted_payloads
                oversized_payload_resilience
                readonly_containers_cannot_be_mutated
                missing_or_corrupted_key_changes_nothing
                forged_identity_is_rejected
                locked_source_stays_locked
                addresses_of_the_system_are_not_in_the_class
    """

    def build_failedChangeSystemState(self, readOnly: bool = False):
        return FailedChangeSystemState(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetSystemName="office-computer",
            targetSystemMachine="AMD64",
            targetSystemComponentCount=4,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="failedChangeSystemState",
            event="failed change system state",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="FailedChangeSystemState",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="FailedChangeSystemState",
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
            self.failedChangeSystemState = self.build_failedChangeSystemState()

    def build_source(self):
        return System(id=55, className="CustomSystem", classId=12, classCode=0x120, systemName="office-computer", systemMachine="AMD64", systemComponents={"processor": Processor(componentName="test processor")}, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.failedChangeSystemState.lock()
        checksum = self.failedChangeSystemState.checksum

        for attributeName, forgedValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
            ("targetSystemName", "new-computer"),
            ("targetSystemMachine", "arm64"),
            ("targetSystemComponentCount", 5),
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
                setattr(self.failedChangeSystemState, attributeName, forgedValue)

        forgedDict = FailedChangeSystemState(id=666, readOnly=False).to_dict()
        assert self.failedChangeSystemState.set_target_from_instance(self.build_source()) == False
        assert self.failedChangeSystemState.set_target_from_system(self.build_source()) == False
        assert self.failedChangeSystemState.treat() == False
        assert self.failedChangeSystemState.untreat() == False
        assert self.failedChangeSystemState.update({"targetId": 666, "readOnly": False}) == False
        assert self.failedChangeSystemState.from_dict(forgedDict) == False
        assert self.failedChangeSystemState.from_json(json.dumps(forgedDict)) == False
        assert self.failedChangeSystemState.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.failedChangeSystemState.readOnly == True
        assert self.failedChangeSystemState.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.failedChangeSystemState.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.failedChangeSystemState, attributeName, forgedValue)

        assert self.failedChangeSystemState.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.failedChangeSystemState.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.failedChangeSystemState.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.failedChangeSystemState.from_bytes(badBytes) == False

        assert self.failedChangeSystemState.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.failedChangeSystemState.from_dict(self.failedChangeSystemState.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.failedChangeSystemState.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.failedChangeSystemState.targetClassName = "A" * 100_000
        assert self.failedChangeSystemState.isConform == True
        assert FailedChangeSystemState.__init_from_bytes__(self.failedChangeSystemState.to_bytes()) == self.failedChangeSystemState

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.failedChangeSystemState.lock()
        checksum = self.failedChangeSystemState.checksum

        self.failedChangeSystemState.extraData["audit"]["history"].append(3)
        self.failedChangeSystemState.tags.append("forged")
        self.failedChangeSystemState.to_dict()["extraData"]["forged"] = True
        self.failedChangeSystemState.to_dict()["tags"].append("forged")
        assert self.failedChangeSystemState.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.failedChangeSystemState.to_dict()
        target = FailedChangeSystemState(readOnly=False)
        checksum = target.checksum

        for key in [
            "stateName",
            "oldState",
            "newState",
            "targetSystemName",
            "targetSystemMachine",
            "targetSystemComponentCount",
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
            FailedChangeSystemState.__init_from_dict__(self.failedChangeSystemState.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedFailedChangeSystemState = self.build_failedChangeSystemState(readOnly=True)
        rebuilt = FailedChangeSystemState.__init_from_json__(lockedFailedChangeSystemState.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedFailedChangeSystemState.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"

    def test_security_addresses_of_the_system_are_not_in_the_class(self):
        source = self.build_source()
        source.systemIp = "198.51.100.7"
        source.systemMacAddress = "02:00:00:aa:bb:01"
        assert self.failedChangeSystemState.set_target_from_instance(source) == True
        assert "198.51.100.7" not in self.failedChangeSystemState.to_json()
        assert "02:00:00:aa:bb:01" not in self.failedChangeSystemState.to_json()
        assert "198.51.100.7" not in str(self.failedChangeSystemState)
