"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventEvent import *

class Test_eventEvent_s(unittest.TestCase):
    """
        security testing class of the EventEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_event, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed targetEventId/targetClassUuid, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = EventEvent(
            id=1,
            targetEventId=100,
            targetEventType="classEvent",
            targetEventName="class created",
            targetEventCode=201,
            targetId=42,
            targetClassUuid="locked-target-event-uuid-1234",
            targetClassName="ClassCreated",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=500,
            eventType="eventEvent",
            event="Locked event event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=100,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="EventEvent",
            description="Locked event event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="EventEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Event event class",
            tags=["event", "meta", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = EventEvent(
            id=2,
            targetEventId=10,
            targetEventType="event",
            targetEventName="base event",
            targetEventCode=100,
            targetId=10,
            targetClassUuid="writable-target-event-uuid",
            targetClassName="Event",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=501,
            eventType="eventEvent",
            event="Writable event event",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("targetEventId", 999),
            ("targetEventType", "forgedType"),
            ("targetEventName", "forgedName"),
            ("targetEventCode", 999),
            ("targetId", 999),
            ("targetClassUuid", "forged-uuid"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerEvent = Event(id=666, eventId=666, eventType="evilEvent", event="evil", eventCode=666)
        assert self.lockedEvent.set_target_from_event(attackerEvent) == False
        assert self.lockedEvent.targetEventId == 100
        assert self.lockedEvent.targetId == 42

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"targetEventId": 999, "readOnly": False}) == False
        assert self.lockedEvent.readOnly == True

        maliciousDict = self.writableEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEvent.from_dict(maliciousDict) == False
        assert self.lockedEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEvent.uuid
        originalChecksum = self.writableEvent.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEvent, attrName, forgedValue)

        assert self.writableEvent.uuid == originalUuid
        assert self.writableEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEvent.from_bytes(badBytes) == False

        originalTargetName = self.writableEvent.targetEventName
        pollutionPayload = {
            "_targetEventName": "forged_name",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.targetEventName == originalTargetName
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "E" * 100_000
        self.writableEvent.targetEventName = largeName
        assert len(self.writableEvent.targetEventName) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = EventEvent(
            id=10,
            targetEventId=55,
            targetEventType="classEvent",
            targetEventName="class saved",
            targetEventCode=200,
            targetId=55,
            targetClassUuid="trusted-target-event-uuid",
            targetClassName="ClassSaved",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=600,
            eventType="eventEvent",
            event="Trusted event event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("targetEventId", 56),
            ("targetEventName", "spoofed_event"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = EventEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_event(Event(eventId=666)) == False