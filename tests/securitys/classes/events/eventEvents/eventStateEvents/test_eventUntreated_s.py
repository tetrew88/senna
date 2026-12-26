"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventStateEvents.eventUntreated import *

class Test_eventUntreated_s(unittest.TestCase):
    """
        security testing class of the EventUntreated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventUntreated = EventUntreated(
            id=1,
            stateName="processed",
            oldState="True",
            newState="False",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="locked-untreated-uuid-1234",
            targetClassName="LockedUntreatedEvent",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=204,
            eventType="eventUntreated",
            event="Locked event untreated event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="EventUntreated",
            description="Locked event untreated event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="EventUntreated",
            isActive=True,
            instanceVersion=1,
            classDescription="Event untreated event class",
            tags=["event", "untreated", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventUntreated = EventUntreated(
            id=2,
            stateName="processed",
            oldState="True",
            newState="False",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=10,
            targetClassUuid="writable-untreated-uuid",
            targetClassName="WritableUntreatedEvent",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("stateName", "readOnly"),
            ("oldState", "False"),
            ("newState", "True"),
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
                setattr(self.lockedEventUntreated, attrName, maliciousValue)

        attackerInstance = Event(id=666, className="AttackerEvent", classId=99, classCode=0x666)
        assert self.lockedEventUntreated.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventUntreated.set_target_from_event(attackerInstance) == False
        assert self.lockedEventUntreated.targetEventId == 100
        assert self.lockedEventUntreated.targetId == 42
        assert self.lockedEventUntreated.stateName == "processed"

        assert self.lockedEventUntreated.treat() == False
        assert self.lockedEventUntreated.untreat() == False
        assert self.lockedEventUntreated.update({"newState": "True", "readOnly": False}) == False
        assert self.lockedEventUntreated.readOnly == True

        maliciousDict = self.writableEventUntreated.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventUntreated.from_dict(maliciousDict) == False
        assert self.lockedEventUntreated.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventUntreated.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventUntreated.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventUntreated.uuid
        originalChecksum = self.writableEventUntreated.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventUntreated, attrName, forgedValue)

        assert self.writableEventUntreated.uuid == originalUuid
        assert self.writableEventUntreated.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventUntreated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventUntreated.from_bytes(badBytes) == False

        originalNewState = self.writableEventUntreated.newState
        pollutionPayload = {
            "_stateName": "forged_state",
            "_newState": "True",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventUntreated.update(pollutionPayload) == False
        assert self.writableEventUntreated.newState == originalNewState
        assert self.writableEventUntreated.readOnly == False

        corruptedDateDict = self.writableEventUntreated.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventUntreated.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "A" * 100_000
        self.writableEventUntreated.targetClassName = largeName
        assert len(self.writableEventUntreated.targetClassName) == 100_000
        assert self.writableEventUntreated.isConform == True
        assert isinstance(self.writableEventUntreated.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = EventUntreated(
            id=10,
            stateName="processed",
            oldState="True",
            newState="False",
            targetEventId=100,
            targetEventType="systemEvent",
            targetEventName="system boot",
            targetEventCode=201,
            targetId=55,
            targetClassUuid="trusted-untreated-uuid",
            targetClassName="TrustedUntreatedEvent",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=304,
            eventType="eventUntreated",
            event="Trusted event untreated event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("stateName", "readOnly"),
            ("oldState", "False"),
            ("newState", "True"),
            ("targetEventId", 101),
            ("targetEventName", "spoofed_event"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = EventUntreated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(Event(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return EventUntreated(
            stateName="processed_identity",
            oldState="True_identity",
            newState="False_identity",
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
            event="event untreated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="EventUntreated_identity",
            description="instance of event untreated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="EventUntreated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an event untreated event_identity",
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
            target = EventUntreated(readOnly=False)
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
            target = EventUntreated(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            EventUntreated.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = EventUntreated.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
