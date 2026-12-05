"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.error import *

class Test_error_s(unittest.TestCase):
    """
        security testing class of the Error

            test scenarios:
                1. Read-only bypass attempts (setters, update, treat/untreat, deserialization)
                2. Protected error & system attributes tampering (eventDatetime, uuid, checksum, isConform, isExpired)
                3. Malicious & malformed payloads injection (corrupted JSON/bytes, invalid ISO dates, attribute pollution)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on error fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = Error(
            id=1,
            eventId=500,
            eventType="criticalError",
            event="Kernel panic detected",
            subEvent="memoryCorruption",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="Error",
            description="Locked critical error",
            extraData={"module": "memory_manager"},
            classId=20,
            classLevel=3,
            classCode=0x500,
            className="CriticalError",
            isActive=True,
            instanceVersion=1,
            classDescription="Critical error class",
            tags=["error", "critical"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = Error(
            id=2,
            eventId=501,
            eventType="warningError",
            event="Minor timeout",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        # 1. Tentatives via tous les setters publics hérités
        readonlySetters = [
            ("id", 999),
            ("eventId", 999),
            ("eventType", "forgedErrorType"),
            ("event", "forged error message"),
            ("subEvent", "forgedSubError"),
            ("eventCode", 200),
            ("eventLevel", 0),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedError, attrName, maliciousValue)

        # 2. Tentatives via les méthodes de mutation et désérialisation
        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.processed == False

        assert self.lockedError.update({
            "eventId": 999,
            "eventCode": 200,
            "processed": True,
            "readOnly": False
        }) == False
        assert self.lockedError.eventId == 500
        assert self.lockedError.eventCode == 500
        assert self.lockedError.readOnly == True

        maliciousDict = self.writableError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedError.from_dict(maliciousDict) == False
        assert self.lockedError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedError.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableError.eventDatetime
        originalUuid = self.writableError.uuid
        originalChecksum = self.writableError.checksum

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
                setattr(self.writableError, attrName, forgedValue)

        assert self.writableError.eventDatetime == originalEventDatetime
        assert self.writableError.uuid == originalUuid
        assert self.writableError.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        # 1. JSON malformés et types non-dict
        corruptedInputs = [
            "",
            "{invalid_json",
            "[]",
            "null",
            "12345",
            '"just_a_string"',
        ]

        for payload in corruptedInputs:
            assert self.writableError.from_json(payload) == False

        # 2. Bytes invalides (non UTF-8 / tronqués)
        invalidBytesPayloads = [
            b"\xff\xfe\xfd",
            b"\x80\x81\x82",
            b"{incomplete",
            b"",
        ]

        for badBytes in invalidBytesPayloads:
            assert self.writableError.from_bytes(badBytes) == False

        # 3. Tentative de pollution d'attributs privés via update()
        originalEventDatetime = self.writableError.eventDatetime
        pollutionPayload = {
            "_eventDatetime": datetime(1999, 1, 1),
            "eventDatetime": datetime(1999, 1, 1),
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedError",
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.eventDatetime == originalEventDatetime
        assert self.writableError.readOnly == False

        # 4. Injection de date ISO corrompue dans from_dict()
        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTrace = "E" * 100_000
        self.writableError.event = largeTrace
        assert len(self.writableError.event) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = Error(
            id=10,
            eventId=888,
            eventType="permissionError",
            event="Access denied",
            subEvent="rootRequired",
            eventCode=403,
            eventLevel=3,
            processed=False,
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]

        assert err.checksum == trustedChecksum

        # Altération de chaque champ critique d'Error et vérification que le checksum change
        sensitiveErrorMutations = [
            ("id", 11),
            ("eventId", 889),
            ("eventType", "permissionErrorTampered"),
            ("event", "Access granted"),
            ("subEvent", "guestAllowed"),
            ("eventCode", 200),
            ("eventLevel", 0),
            ("processed", True),
            ("eventDatetimeIsoFormat", "2026-01-01T00:00:01"),
        ]

        for field, alteredValue in sensitiveErrorMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = Error(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        # Vérifie que clone(readOnly=True) produit une erreur verrouillée non modifiable
        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.treat() == False