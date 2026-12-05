"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.unknownEvent import *

class Test_unknownEvent_s(unittest.TestCase):
    """
        security testing class of the UnknownEvent

            test scenarios:
                1. Read-only bypass attempts (setters, update, treat/untreat, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedUnknownEvent = UnknownEvent(
            id=1,
            eventId=404,
            eventType="unknownEvent",
            event="Unknown command packet",
            subEvent="invalidOpcode",
            eventDatetime=datetime.now(),
            eventCode=404,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="UnknownEvent",
            description="Locked unknown event",
            extraData={"opcode": "0xFF"},
            classId=40,
            classLevel=3,
            classCode=0x404,
            className="UnknownEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Unknown event error class",
            tags=["error", "unknown", "security"],
            sourceName="packet_inspector",
            timeToLive=600,
            priority=3
        )

        self.writableUnknownEvent = UnknownEvent(
            id=2,
            eventId=405,
            eventType="unknownEvent",
            event="Minor unknown event",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("eventId", 999),
            ("eventType", "forgedType"),
            ("event", "forged message"),
            ("subEvent", "forgedSubEvent"),
            ("eventCode", 200),
            ("eventLevel", 0),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedUnknownEvent, attrName, maliciousValue)

        assert self.lockedUnknownEvent.treat() == False
        assert self.lockedUnknownEvent.untreat() == False
        assert self.lockedUnknownEvent.processed == False

        assert self.lockedUnknownEvent.update({
            "eventId": 999,
            "eventCode": 200,
            "processed": True,
            "readOnly": False
        }) == False
        assert self.lockedUnknownEvent.eventId == 404
        assert self.lockedUnknownEvent.readOnly == True

        maliciousDict = self.writableUnknownEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedUnknownEvent.from_dict(maliciousDict) == False
        assert self.lockedUnknownEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedUnknownEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedUnknownEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableUnknownEvent.eventDatetime
        originalUuid = self.writableUnknownEvent.uuid
        originalChecksum = self.writableUnknownEvent.checksum

        protectedAttributes = [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("strEventDatetime", "tampered date"),
            ("eventDatetimeIsoFormat", "1999-01-01T00:00:00"),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]

        for attrName, forgedValue in protectedAttributes:
            with self.assertRaises(PermissionError):
                setattr(self.writableUnknownEvent, attrName, forgedValue)

        assert self.writableUnknownEvent.eventDatetime == originalEventDatetime
        assert self.writableUnknownEvent.uuid == originalUuid
        assert self.writableUnknownEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableUnknownEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableUnknownEvent.from_bytes(badBytes) == False

        originalEventDatetime = self.writableUnknownEvent.eventDatetime
        pollutionPayload = {
            "_eventDatetime": datetime(1999, 1, 1),
            "eventDatetime": datetime(1999, 1, 1),
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedUnknownEvent",
            "checksum": "forged-checksum"
        }

        assert self.writableUnknownEvent.update(pollutionPayload) == False
        assert self.writableUnknownEvent.eventDatetime == originalEventDatetime
        assert self.writableUnknownEvent.readOnly == False

        corruptedDateDict = self.writableUnknownEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableUnknownEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largePayload = "U" * 100_000
        self.writableUnknownEvent.event = largePayload
        assert len(self.writableUnknownEvent.event) == 100_000
        assert self.writableUnknownEvent.isConform == True
        assert isinstance(self.writableUnknownEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = UnknownEvent(
            id=10,
            eventId=999,
            eventType="unknownEvent",
            event="Unknown payload",
            subEvent="unknownSub",
            eventCode=404,
            eventLevel=2,
            processed=False,
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("eventId", 1000),
            ("eventType", "unknownEventTampered"),
            ("event", "Known payload"),
            ("subEvent", "knownSub"),
            ("eventCode", 200),
            ("eventLevel", 0),
            ("processed", True),
            ("eventDatetimeIsoFormat", "2026-01-01T00:00:01"),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = UnknownEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.treat() == False