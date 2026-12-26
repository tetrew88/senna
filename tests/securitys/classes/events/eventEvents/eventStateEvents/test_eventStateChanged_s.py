"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventStateChanged import *

class Test_eventStateChanged_s(unittest.TestCase):
    """
        security testing class of the EventStateChanged

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventStateChanged = EventStateChanged(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="locked-state-changed-uuid-1234",
            targetClassName="LockedStateChangedEvent",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=215,
            eventType="eventStateChanged",
            event="Locked event state changed event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="EventStateChanged",
            description="Locked event state changed event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="EventStateChanged",
            isActive=True,
            instanceVersion=1,
            classDescription="Event state changed event class",
            tags=["event", "state", "changed", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventStateChanged = EventStateChanged(
            id=2,
            stateName="classLevel",
            oldState="1",
            newState="2",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=10,
            targetClassUuid="writable-state-changed-uuid",
            targetClassName="WritableStateChangedEvent",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("stateName", "readOnly"),
            ("oldState", "True"),
            ("newState", "False"),
            ("targetEventId", 999),
            ("targetEventType", "forgedType"),
            ("targetEventName", "forgedName"),
            ("targetEventCode", 999),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedEvent"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEventStateChanged, attrName, maliciousValue)

        attackerInstance = Event(id=666, className="AttackerEvent", classId=99, classCode=0x666)
        assert self.lockedEventStateChanged.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventStateChanged.set_target_from_event(attackerInstance) == False
        assert self.lockedEventStateChanged.targetEventId == 100
        assert self.lockedEventStateChanged.targetId == 42
        assert self.lockedEventStateChanged.stateName == "isActive"

        assert self.lockedEventStateChanged.treat() == False
        assert self.lockedEventStateChanged.untreat() == False
        assert self.lockedEventStateChanged.update({"newState": "False", "readOnly": False}) == False
        assert self.lockedEventStateChanged.readOnly == True

        maliciousDict = self.writableEventStateChanged.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventStateChanged.from_dict(maliciousDict) == False
        assert self.lockedEventStateChanged.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventStateChanged.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventStateChanged.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventStateChanged.uuid
        originalChecksum = self.writableEventStateChanged.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventStateChanged, attrName, forgedValue)

        assert self.writableEventStateChanged.uuid == originalUuid
        assert self.writableEventStateChanged.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventStateChanged.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventStateChanged.from_bytes(badBytes) == False

        originalStateName = self.writableEventStateChanged.stateName
        pollutionPayload = {
            "_stateName": "forged_state",
            "_newState": "999",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventStateChanged.update(pollutionPayload) == False
        assert self.writableEventStateChanged.stateName == originalStateName
        assert self.writableEventStateChanged.readOnly == False

        corruptedDateDict = self.writableEventStateChanged.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventStateChanged.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeState = "S" * 100_000
        self.writableEventStateChanged.newState = largeState
        assert len(self.writableEventStateChanged.newState) == 100_000
        assert self.writableEventStateChanged.isConform == True
        assert isinstance(self.writableEventStateChanged.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = EventStateChanged(
            id=10,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=55,
            targetClassUuid="trusted-state-changed-uuid",
            targetClassName="TrustedStateChangedEvent",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=315,
            eventType="eventStateChanged",
            event="Trusted event state changed event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("stateName", "readOnly"),
            ("oldState", "True"),
            ("newState", "False"),
            ("targetEventId", 101),
            ("targetEventName", "spoofed_event"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = EventStateChanged(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(Event(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventStateChanged(
            stateName="_identity",
            oldState="_identity",
            newState="_identity",
            targetEventId=1,
            targetEventType="_identity",
            targetEventName="_identity",
            targetEventCode=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="eventStateEvent_identity",
            event="event state changed_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventStateChanged_identity",
            description="instance of event state changed event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventStateChanged_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event state changed event_identity",
            tags=['identity', 'nested'],
            sourceName="senna core_identity",
            timeToLive=1,
            priority=1,
            readOnly=readOnly
        )


    def test_security_readonly_containers_cannot_be_mutated(self):
        instance = self.build_identity_instance(readOnly=True)
        checksum = instance.checksum

        instance.extraData["intrus"] = True
        instance.tags.append("intrus")
        instance.to_dict()["tags"].append("intrus")
        instance.to_dict()["extraData"]["intrus"] = True

        assert instance.checksum == checksum


    def test_security_readonly_nested_extraData_cannot_be_mutated(self):
        instance = self.build_identity_instance()
        instance.extraData = {"audit": {"history": [1]}}
        instance.lock()
        checksum = instance.checksum

        instance.extraData["audit"]["history"].append(2)

        assert instance.checksum == checksum


    def test_security_from_dict_missing_key_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        requiredKeys = [
            "stateName",
            "oldState",
            "newState",
            "targetEventId",
            "targetEventType",
            "targetEventName",
            "targetEventCode",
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
            "instanceVersion",
        ]

        for key in requiredKeys:
            target = EventStateChanged(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "stateName",
            "oldState",
            "newState",
            "targetEventId",
            "targetEventType",
            "targetEventName",
            "targetEventCode",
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
            "instanceVersion",
        ]

        for key in corruptedKeys:
            target = EventStateChanged(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            EventStateChanged.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = EventStateChanged.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
