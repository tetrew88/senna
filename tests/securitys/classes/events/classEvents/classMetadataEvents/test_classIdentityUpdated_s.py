"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *

class Test_classIdentityUpdated_s(unittest.TestCase):
    """
        security testing class of the ClassIdentityUpdated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed metadataField/modifiedKeys, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEvent = ClassIdentityUpdated(
            id=1,
            metadataField="identity",
            modifiedKeys=["className", "classCode"],
            targetId=42,
            targetClassUuid="locked-identity-uuid-1234",
            targetClassName="LockedIdentityClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=231,
            eventType="classMetadataEvent",
            event="Locked class identity updated event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassIdentityUpdated",
            description="Locked class identity updated event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassIdentityUpdated",
            isActive=True,
            instanceVersion=1,
            classDescription="Class identity updated event class",
            tags=["class", "identity", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEvent = ClassIdentityUpdated(
            id=2,
            metadataField="identity",
            modifiedKeys=[],
            targetId=10,
            targetClassUuid="writable-identity-uuid",
            targetClassName="WritableIdentityClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("metadataField", "forgedField"),
            ("modifiedKeys", ["forgedKey"]),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedClass"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEvent, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedEvent.targetId == 42
        assert self.lockedEvent.modifiedKeys == ["className", "classCode"]

        assert self.lockedEvent.treat() == False
        assert self.lockedEvent.untreat() == False
        assert self.lockedEvent.update({"modifiedKeys": ["forged"], "readOnly": False}) == False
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

        originalKeys = list(self.writableEvent.modifiedKeys)
        pollutionPayload = {
            "_metadataField": "forged_field",
            "_modifiedKeys": ["forged_key"],
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEvent.update(pollutionPayload) == False
        assert self.writableEvent.modifiedKeys == originalKeys
        assert self.writableEvent.readOnly == False

        corruptedDateDict = self.writableEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeKeys = [f"identity_attr_{i}" for i in range(10_000)]
        self.writableEvent.modifiedKeys = largeKeys
        assert len(self.writableEvent.modifiedKeys) == 10_000
        assert self.writableEvent.isConform == True
        assert isinstance(self.writableEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassIdentityUpdated(
            id=10,
            metadataField="identity",
            modifiedKeys=["className"],
            targetId=55,
            targetClassUuid="trusted-identity-uuid",
            targetClassName="TrustedIdentityClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=331,
            eventType="classMetadataEvent",
            event="Trusted class identity updated event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("metadataField", "extraData"),
            ("modifiedKeys", ["spoofedAttr"]),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassIdentityUpdated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False