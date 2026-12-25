"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *

class Test_eventAccessEvent_s(unittest.TestCase):
    """
        security testing class of the EventAccessEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_event, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed accessorName/accessType, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = EventAccessEvent(
            id=1,
            accessorName="audit_service",
            accessType="inspect",
            targetEventId=100,
            targetEventUuid="locked-target-event-uuid-1234",
            targetEventType="classEvent",
            targetEventName="class created",
            targetEventCode=201,
            eventId=502,
            eventType="eventAccessEvent",
            event="Locked event access event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=100,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="EventAccessEvent",
            description="Locked event access event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="EventAccessEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Event access event class",
            tags=["event", "access", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = EventAccessEvent(
            id=2,
            accessorName="reader_worker",
            accessType="read",
            targetEventId=10,
            targetEventUuid="writable-target-event-uuid",
            targetEventType="event",
            targetEventName="base event",
            targetEventCode=100,
            eventId=503,
            eventType="eventAccessEvent",
            event="Writable event access event",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("accessorName", "forged_accessor"),
            ("accessType", "forged_type"),
            ("targetEventId", 999),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerEvent = Event(eventId=666, eventType="evilEvent", event="evil", eventCode=666)
        assert self.lockedEvent.set_target_from_event(attackerEvent) == False
        assert self.lockedEvent.targetEventId == 100

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"accessorName": "forged", "readOnly": False}) == False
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

        originalAccessor = self.writableEvent.accessorName
        pollutionPayload = {
            "_accessorName": "forged_accessor",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.accessorName == originalAccessor
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeAccessor = "A" * 100_000
        self.writableEvent.accessorName = largeAccessor
        assert len(self.writableEvent.accessorName) == 100_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = EventAccessEvent(
            id=10,
            accessorName="audit_service",
            accessType="inspect",
            targetEventId=55,
            targetEventUuid="trusted-target-event-uuid",
            targetEventType="classEvent",
            targetEventName="class saved",
            targetEventCode=200,
            eventId=602,
            eventType="eventAccessEvent",
            event="Trusted event access event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("accessorName", "spoofed_accessor"),
            ("accessType", "spoofed_type"),
            ("targetEventId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = EventAccessEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_event(Event(eventId=666)) == False