"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classComparisonEvents.classDiffChecked import *

class Test_classDiffChecked_s(unittest.TestCase):
    """
        security testing class of the ClassDiffChecked

            test scenarios:
                1. Read-only bypass attempts (setters, compare_instances, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed differences/isEqual, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ClassDiffChecked(
            id=1,
            differences={"isActive": {"old": True, "new": False}},
            isEqual=False,
            comparedId=99,
            comparedClassUuid="locked-compared-uuid-5678",
            comparedClassName="LockedComparedClass",
            comparedClassId=11,
            comparedClassCode=0x101,
            targetId=42,
            targetClassUuid="locked-target-uuid-1234",
            targetClassName="LockedTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=227,
            eventType="classComparisonEvent",
            event="Locked class diff checked event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassDiffChecked",
            description="Locked class diff checked event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassDiffChecked",
            isActive=True,
            instanceVersion=1,
            classDescription="Class diff checked event class",
            tags=["class", "diff", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ClassDiffChecked(
            id=2,
            differences={},
            isEqual=True,
            comparedId=20,
            comparedClassUuid="writable-compared-uuid",
            comparedClassName="WritableComparedClass",
            comparedClassId=6,
            comparedClassCode=0x60,
            targetId=10,
            targetClassUuid="writable-target-uuid",
            targetClassName="WritableTargetClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("differences", {}),
            ("isEqual", True),
            ("comparedId", 999),
            ("targetId", 999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        inst1 = MainClass(id=666)
        inst2 = MainClass(id=667)
        assert self.lockedEvent.compare_instances(inst1, inst2) == False
        assert self.lockedEvent.isEqual == False
        assert self.lockedEvent.targetId == 42

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"isEqual": True, "readOnly": False}) == False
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

        originalIsEqual = self.writableEvent.isEqual
        pollutionPayload = {
            "_differences": {"hacked": True},
            "_isEqual": False,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.isEqual == originalIsEqual
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeDiff = {f"field_{i}": {"old": i, "new": i + 1} for i in range(5_000)}
        self.writableEvent.differences = largeDiff
        assert len(self.writableEvent.differences) == 5_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassDiffChecked(
            id=10,
            differences={"priority": {"old": 0, "new": 3}},
            isEqual=False,
            comparedId=77,
            comparedClassUuid="trusted-compared-uuid",
            comparedClassName="TrustedComparedClass",
            comparedClassId=13,
            comparedClassCode=0x130,
            targetId=55,
            targetClassUuid="trusted-target-uuid",
            targetClassName="TrustedTargetClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=327,
            eventType="classComparisonEvent",
            event="Trusted class diff checked event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("differences", {}),
            ("isEqual", True),
            ("comparedId", 78),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassDiffChecked(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.compare_instances(MainClass(id=1), MainClass(id=2)) == False
