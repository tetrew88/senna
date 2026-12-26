"""extra import"""
import json
import unittest
from datetime import datetime

from freezegun import freeze_time

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentComparisonEvent import *

class Test_systemComponentComparisonEvent_s(unittest.TestCase):
    """
        security testing class of the SystemComponentComparisonEvent

            attribute:
                systemComponentComparisonEvent: class to test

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

    def build_systemComponentComparisonEvent(self, readOnly: bool = False):
        return SystemComponentComparisonEvent(
            id=1,
            comparedId=50,
            comparedClassUuid="test-compared-uuid",
            comparedClassName="TestCompared",
            comparedClassId=14,
            comparedClassCode=320,
            targetComponentName="test component",
            targetComponentType="graphicCard",
            targetSystemId=7,
            targetId=42,
            targetClassUuid="test-target-uuid-1234",
            targetClassName="TestTarget",
            targetClassId=10,
            targetClassCode=256,
            eventId=20,
            eventType="systemComponentComparisonEvent",
            event="system component comparison event",
            subEvent="testSubEvent",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=200,
            eventLevel=1,
            processed=False,
            readOnly=readOnly,
            classType="SystemComponentComparisonEvent",
            description="testDescription",
            extraData={"audit": {"history": [1, 2]}},
            classId=5,
            classLevel=1,
            classCode=16,
            className="SystemComponentComparisonEvent",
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
            self.systemComponentComparisonEvent = self.build_systemComponentComparisonEvent()

    def build_source(self):
        return SystemComponent(id=55, className="CustomComponent", classId=12, classCode=0x120, componentName="test card", componentType="graphicCard", systemId=7, readOnly=False)

    def test_security_readonly_bypass_attempts(self):
        self.systemComponentComparisonEvent.lock()
        checksum = self.systemComponentComparisonEvent.checksum

        for attributeName, forgedValue in [
            ("comparedId", 51),
            ("comparedClassUuid", "new-compared-uuid"),
            ("comparedClassName", "NewCompared"),
            ("comparedClassId", 15),
            ("comparedClassCode", 321),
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
                setattr(self.systemComponentComparisonEvent, attributeName, forgedValue)

        forgedDict = SystemComponentComparisonEvent(id=666, readOnly=False).to_dict()
        assert self.systemComponentComparisonEvent.set_target_from_instance(self.build_source()) == False
        assert self.systemComponentComparisonEvent.set_target_from_component(self.build_source()) == False
        assert self.systemComponentComparisonEvent.treat() == False
        assert self.systemComponentComparisonEvent.untreat() == False
        assert self.systemComponentComparisonEvent.update({"targetId": 666, "readOnly": False}) == False
        assert self.systemComponentComparisonEvent.from_dict(forgedDict) == False
        assert self.systemComponentComparisonEvent.from_json(json.dumps(forgedDict)) == False
        assert self.systemComponentComparisonEvent.from_bytes(json.dumps(forgedDict).encode(BYTES_ENCODING)) == False
        assert self.systemComponentComparisonEvent.readOnly == True
        assert self.systemComponentComparisonEvent.checksum == checksum

    def test_security_protected_attributes_tampering(self):
        checksum = self.systemComponentComparisonEvent.checksum

        for attributeName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True)
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.systemComponentComparisonEvent, attributeName, forgedValue)

        assert self.systemComponentComparisonEvent.checksum == checksum

    def test_security_malicious_and_corrupted_payloads(self):
        checksum = self.systemComponentComparisonEvent.checksum

        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.systemComponentComparisonEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.systemComponentComparisonEvent.from_bytes(badBytes) == False

        assert self.systemComponentComparisonEvent.update({"_targetId": 666, "_uuid": "forged-uuid", "_readOnly": True, "checksum": "forged"}) == False
        assert self.systemComponentComparisonEvent.from_dict(self.systemComponentComparisonEvent.to_dict() | {"eventDatetimeIsoFormat": "INVALID_ISO; DROP TABLE systems;"}) == False
        assert self.systemComponentComparisonEvent.checksum == checksum

    def test_security_oversized_payload_resilience(self):
        self.systemComponentComparisonEvent.targetClassName = "A" * 100_000
        assert self.systemComponentComparisonEvent.isConform == True
        assert SystemComponentComparisonEvent.__init_from_bytes__(self.systemComponentComparisonEvent.to_bytes()) == self.systemComponentComparisonEvent

    def test_security_readonly_containers_cannot_be_mutated(self):
        self.systemComponentComparisonEvent.lock()
        checksum = self.systemComponentComparisonEvent.checksum

        self.systemComponentComparisonEvent.extraData["audit"]["history"].append(3)
        self.systemComponentComparisonEvent.tags.append("forged")
        self.systemComponentComparisonEvent.to_dict()["extraData"]["forged"] = True
        self.systemComponentComparisonEvent.to_dict()["tags"].append("forged")
        assert self.systemComponentComparisonEvent.checksum == checksum

    def test_security_missing_or_corrupted_key_changes_nothing(self):
        data = self.systemComponentComparisonEvent.to_dict()
        target = SystemComponentComparisonEvent(readOnly=False)
        checksum = target.checksum

        for key in [
            "comparedId",
            "comparedClassUuid",
            "comparedClassName",
            "comparedClassId",
            "comparedClassCode",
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
            SystemComponentComparisonEvent.__init_from_dict__(self.systemComponentComparisonEvent.to_dict() | {"uuid": 42})

    def test_security_locked_source_stays_locked(self):
        lockedSystemComponentComparisonEvent = self.build_systemComponentComparisonEvent(readOnly=True)
        rebuilt = SystemComponentComparisonEvent.__init_from_json__(lockedSystemComponentComparisonEvent.to_json())
        assert rebuilt.readOnly == True
        assert rebuilt.uuid == lockedSystemComponentComparisonEvent.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "forged"
