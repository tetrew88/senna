"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.errors.toolErrors.systemToolErrors.operatingSystemToolErrors.operatingSystemToolError import *

class Test_operatingSystemToolError_s(unittest.TestCase):
    """
        security testing class of the OperatingSystemToolError

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected error & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed operatingSystemValue/operatingSystemAction, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedError = OperatingSystemToolError(
            id=1,
            operatingSystemValue="release",
            operatingSystemAction="read",
            targetToolId=100,
            targetToolType="operatingSystemTool",
            targetToolName="os manager",
            targetToolVersion="2.0.1",
            targetId=42,
            targetClassUuid="locked-time-tool-error-uuid-1234",
            targetClassName="LockedOperatingSystemTool",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=362,
            eventType="operatingSystemToolError",
            event="Locked operating system tool error",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=500,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="OperatingSystemToolError",
            description="Locked operating system tool error",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="OperatingSystemToolError",
            isActive=True,
            instanceVersion=1,
            classDescription="Operating system tool error class",
            tags=["operatingSystemTool", "read", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableError = OperatingSystemToolError(
            id=2,
            operatingSystemValue="2026-02-02T10:00:00",
            operatingSystemAction="read",
            targetToolId=100,
            targetToolType="operatingSystemTool",
            targetToolName="os manager",
            targetToolVersion="2.0.1",
            targetId=10,
            targetClassUuid="writable-time-tool-error-uuid",
            targetClassName="WritableOperatingSystemTool",
            targetClassId=5,
            targetClassCode=0x50,
            eventId=363,
            eventType="operatingSystemToolError",
            event="Writable operating system tool error",
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("operatingSystemValue", "forged_value"),
            ("operatingSystemAction", "forged_action"),
            ("targetToolId", 999),
            ("targetToolType", "forgedType"),
            ("targetToolName", "forgedName"),
            ("targetToolVersion", "9.9.9"),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedError, attrName, maliciousValue)

        attackerInstance = OperatingSystemTool(id=666, className="AttackerTool", classId=99, classCode=0x666)
        assert self.lockedError.set_target_from_instance(attackerInstance) == False
        assert self.lockedError.set_target_from_tool(attackerInstance) == False
        assert self.lockedError.targetToolId == 100
        assert self.lockedError.targetId == 42
        assert self.lockedError.operatingSystemValue == "release"

        assert self.lockedError.treat() == False
        assert self.lockedError.untreat() == False
        assert self.lockedError.update({"operatingSystemValue": "forged", "readOnly": False}) == False
        assert self.lockedError.readOnly == True

        maliciousDict = self.writableError.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedError.from_dict(maliciousDict) == False
        assert self.lockedError.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedError.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedError.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableError.uuid
        originalChecksum = self.writableError.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableError, attrName, forgedValue)

        assert self.writableError.uuid == originalUuid
        assert self.writableError.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableError.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableError.from_bytes(badBytes) == False

        originalOperatingSystemValue = self.writableError.operatingSystemValue
        pollutionPayload = {
            "_operatingSystemValue": "forged_value",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableError.update(pollutionPayload) == False
        assert self.writableError.operatingSystemValue == originalOperatingSystemValue
        assert self.writableError.readOnly == False

        corruptedDateDict = self.writableError.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE operating_system_errors;"
        assert self.writableError.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeValue = "S" * 100_000
        self.writableError.operatingSystemValue = largeValue
        assert len(self.writableError.operatingSystemValue) == 100_000
        assert self.writableError.isConform == True
        assert isinstance(self.writableError.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        err = OperatingSystemToolError(
            id=10,
            operatingSystemValue="release",
            operatingSystemAction="read",
            targetToolId=100,
            targetToolType="operatingSystemTool",
            targetToolName="os manager",
            targetToolVersion="2.0.1",
            targetId=55,
            targetClassUuid="trusted-time-tool-error-uuid",
            targetClassName="TrustedOperatingSystemTool",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=462,
            eventType="operatingSystemToolError",
            event="Trusted operating system tool error",
            readOnly=False
        )
        exported = err.to_dict()
        trustedChecksum = exported["checksum"]
        assert err.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("operatingSystemValue", "1999-01-01T00:00:00"),
            ("operatingSystemAction", "spoofed_action"),
            ("targetToolId", 101),
            ("targetToolName", "spoofed_tool"),
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltErr = OperatingSystemToolError(readOnly=False)
            assert rebuiltErr.from_dict(tamperedData) == True
            assert rebuiltErr.checksum != trustedChecksum

        secureClone = err.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(OperatingSystemTool(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return OperatingSystemToolError(
            operatingSystemValue="_identity",
            operatingSystemAction="_identity",
            targetToolId=1,
            targetToolType="_identity",
            targetToolName="_identity",
            targetToolVersion="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="operatingSystemToolError_identity",
            event="operating system tool error_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=501,
            eventLevel=3,
            processed=True,
            id=1,
            classType="OperatingSystemToolError_identity",
            description="instance of operating system tool error_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="OperatingSystemToolError_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of an operating system tool error_identity",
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
            "operatingSystemValue",
            "operatingSystemAction",
            "targetToolId",
            "targetToolType",
            "targetToolName",
            "targetToolVersion",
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
            target = OperatingSystemToolError(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "operatingSystemValue",
            "operatingSystemAction",
            "targetToolId",
            "targetToolType",
            "targetToolName",
            "targetToolVersion",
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
            target = OperatingSystemToolError(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            OperatingSystemToolError.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = OperatingSystemToolError.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    def test_security_special_values_are_kept_unchanged(self):
        for operatingSystemValue in ["Europe/Paris", "release+00:00", "26 décembre 2026", "1\u202f234\xa0jours", "12月26日", "undecodable\udce9"]:
            source = OperatingSystemToolError(operatingSystemValue=operatingSystemValue)

            for rebuilt in (OperatingSystemToolError.__init_from_json__(source.to_json()), OperatingSystemToolError.__init_from_bytes__(source.to_bytes())):
                assert rebuilt.operatingSystemValue == operatingSystemValue
                assert rebuilt.checksum == source.checksum
