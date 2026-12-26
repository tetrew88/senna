"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.unknownError import *

class Test_unknownError_s(unittest.TestCase):
    """
        security testing class of the UnknownError

            test scenarios:
                1. Read-only bypass attempts (setters, update, treat/untreat, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedUnknownError = UnknownEvent(
            id=1,
            eventId=520,
            eventType="unknownError",
            event="Unrecognized critical error",
            subEvent="invalidOpcode",
            eventDatetime=datetime.now(),
            eventCode=520,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="UnknownError",
            description="Locked unknown error",
            extraData={"opcode": "0xFF"},
            classId=50,
            classLevel=3,
            classCode=0x520,
            className="UnknownError",
            isActive=True,
            instanceVersion=1,
            classDescription="Unknown error class",
            tags=["error", "unknown", "security"],
            sourceName="packet_inspector",
            timeToLive=600,
            priority=3
        )
        self.lockedUnknownError = UnknownError(
            id=1,
            eventId=520,
            eventType="unknownError",
            event="Unrecognized critical error",
            subEvent="invalidOpcode",
            eventDatetime=datetime.now(),
            eventCode=520,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="UnknownError",
            description="Locked unknown error",
            extraData={"opcode": "0xFF"},
            classId=50,
            classLevel=3,
            classCode=0x520,
            className="UnknownError",
            isActive=True,
            instanceVersion=1,
            classDescription="Unknown error class",
            tags=["error", "unknown", "security"],
            sourceName="packet_inspector",
            timeToLive=600,
            priority=3
        )

        self.writableUnknownError = UnknownError(
            id=2,
            eventId=521,
            eventType="unknownError",
            event="Minor unknown error",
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
                setattr(self.lockedUnknownError, attrName, maliciousValue)

        assert self.lockedUnknownError.treat() == False
        assert self.lockedUnknownError.untreat() == False
        assert self.lockedUnknownError.processed == False

        assert self.lockedUnknownError.update({
            "eventId": 999,
            "eventCode": 200,
            "processed": True,
            "readOnly": False
        }) == False
        assert self.lockedUnknownError.eventId == 520
        assert self.lockedUnknownError.readOnly == True

        maliciousDict = self.writableUnknownError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedUnknownError.from_dict(maliciousDict) == False
        assert self.lockedUnknownError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedUnknownError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedUnknownError.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableUnknownError.eventDatetime
        originalUuid = self.writableUnknownError.uuid
        originalChecksum = self.writableUnknownError.checksum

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
                setattr(self.writableUnknownError, attrName, forgedValue)

        assert self.writableUnknownError.eventDatetime == originalEventDatetime
        assert self.writableUnknownError.uuid == originalUuid
        assert self.writableUnknownError.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableUnknownError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableUnknownError.from_bytes(badBytes) == False

        originalEventDatetime = self.writableUnknownError.eventDatetime
        pollutionPayload = {
            "_eventDatetime": datetime(1999, 1, 1),
            "eventDatetime": datetime(1999, 1, 1),
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedUnknownError",
            "checksum": "forged-checksum"
        }

        assert self.writableUnknownError.update(pollutionPayload) == False
        assert self.writableUnknownError.eventDatetime == originalEventDatetime
        assert self.writableUnknownError.readOnly == False

        corruptedDateDict = self.writableUnknownError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE errors;"
        assert self.writableUnknownError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largePayload = "E" * 100_000
        self.writableUnknownError.event = largePayload
        assert len(self.writableUnknownError.event) == 100_000
        assert self.writableUnknownError.isConform == True
        assert isinstance(self.writableUnknownError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = UnknownError(
            id=10,
            eventId=999,
            eventType="unknownError",
            event="Unknown error payload",
            subEvent="unknownSub",
            eventCode=520,
            eventLevel=3,
            processed=False,
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]

        assert err.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("eventId", 1000),
            ("eventType", "unknownErrorTampered"),
            ("event", "Known error payload"),
            ("subEvent", "knownSub"),
            ("eventCode", 200),
            ("eventLevel", 0),
            ("processed", True),
            ("eventDatetimeIsoFormat", "2026-01-01T00:00:01"),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = UnknownError(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True) if False else err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.treat() == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return UnknownError(
            eventId=1,
            eventType="unknownError_identity",
            event="unknown error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="UnknownError_identity",
            description="instance of unknown error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="UnknownError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an unknown error_identity",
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
            target = UnknownError(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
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
            target = UnknownError(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            UnknownError.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = UnknownError.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
