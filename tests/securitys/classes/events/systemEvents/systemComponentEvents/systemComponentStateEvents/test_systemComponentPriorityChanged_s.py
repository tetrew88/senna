"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStateEvents.systemComponentPriorityChanged import *

class Test_systemComponentPriorityChanged_s(unittest.TestCase):
    """
        security testing class of the SystemComponentPriorityChanged

            attribute:
                systemComponentPriorityChanged: class to test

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

    def build_systemComponentPriorityChanged(self, readOnly: bool = False):
        return SystemComponentPriorityChanged(
            id=1,
            stateName="readOnly",
            oldState="False",
            newState="True",
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentPriorityChanged",
            event="system component priority changed",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentPriorityChanged",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentPriorityChanged",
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
            self.systemComponentPriorityChanged = self.build_systemComponentPriorityChanged()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemComponentPriorityChanged.lock()
        checksum = self.systemComponentPriorityChanged.checksum

        for attributeName, forgedValue in [
            ("stateName", "isActive"),
            ("oldState", "old"),
            ("newState", "new"),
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
                setattr(self.systemComponentPriorityChanged, attributeName, forgedValue)

        forgedDict = SystemComponentPriorityChanged(id=666, readOnly=False).to_dict()
        assert self.systemComponentPriorityChanged.set_target_from_instance(self.build_source()) == False
        assert self.systemComponentPriorityChanged.set_target_from_component(self.build_source()) == False
        assert self.systemComponentPriorityChanged.treat() == False
        assert self.systemComponentPriorityChanged.untreat() == False
        assert self.systemComponentPriorityChanged.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemComponentPriorityChanged.from_dict(forgedDict) == False
        assert self.systemComponentPriorityChanged.from_json(json.dumps(forgedDict)) == False
        assert self.systemComponentPriorityChanged.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemComponentPriorityChanged.readOnly == True
        assert self.systemComponentPriorityChanged.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemComponentPriorityChanged.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentPriorityChanged, attributeName, forgedValue)

        assert self.systemComponentPriorityChanged.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemComponentPriorityChanged.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemComponentPriorityChanged.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemComponentPriorityChanged.from_bytes(badBytes) == False

        assert self.systemComponentPriorityChanged.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemComponentPriorityChanged.from_dict(self.systemComponentPriorityChanged.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemComponentPriorityChanged.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemComponentPriorityChanged.targetClassName = "A" * 100_000
        assert self.systemComponentPriorityChanged.isConform == True
        assert SystemComponentPriorityChanged.__init_from_bytes__(self.systemComponentPriorityChanged.to_bytes()) == self.systemComponentPriorityChanged

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemComponentPriorityChanged.lock()
        checksum = self.systemComponentPriorityChanged.checksum

        self.systemComponentPriorityChanged.extraData["audit"]["history"].append(3)
        self.systemComponentPriorityChanged.tags.append("forged")
        self.systemComponentPriorityChanged.to_dict()["extraData"]["forged"] = True
        self.systemComponentPriorityChanged.to_dict()["tags"].append("forged")
        assert self.systemComponentPriorityChanged.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemComponentPriorityChanged.to_dict()
        target = SystemComponentPriorityChanged(readOnly=False)
        checksum = target.checksum

        for key in [
            "stateName",
            "oldState",
            "newState",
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
            SystemComponentPriorityChanged.__init_from_dict__(self.systemComponentPriorityChanged.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemComponentPriorityChanged = self.build_systemComponentPriorityChanged(readOnly=True)
        rebuilt = SystemComponentPriorityChanged.__init_from_json__(lockedSystemComponentPriorityChanged.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemComponentPriorityChanged.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
