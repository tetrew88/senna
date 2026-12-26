"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classStateEvents.classActivated import *

class Test_classActivated_s(unittest.TestCase):
    """
        security testing class of the ClassActivated

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed stateName/oldState/newState, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassActivated = ClassActivated(
            id=1,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=42,
            targetClassUuid="locked-activated-uuid-1234",
            targetClassName="LockedActivatedClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=204,
            eventType="classActivated",
            event="Locked class activated event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassActivated",
            description="Locked class activated event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassActivated",
            isActive=True,
            instanceVersion=1,
            classDescription="Class activated event class",
            tags=["class", "activated", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassActivated = ClassActivated(
            id=2,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=10,
            targetClassUuid="writable-activated-uuid",
            targetClassName="WritableActivatedClass",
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
                setattr(self.lockedClassActivated, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassActivated.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassActivated.targetId == 42
        assert self.lockedClassActivated.stateName == "isActive"

        assert self.lockedClassActivated.treat() == False
        assert self.lockedClassActivated.untreat() == False
        assert self.lockedClassActivated.update({"newState": "False", "readOnly": False}) == False
        assert self.lockedClassActivated.readOnly == True

        maliciousDict = self.writableClassActivated.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassActivated.from_dict(maliciousDict) == False
        assert self.lockedClassActivated.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassActivated.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassActivated.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableClassActivated.uuid
        originalChecksum = self.writableClassActivated.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableClassActivated, attrName, forgedValue)

        assert self.writableClassActivated.uuid == originalUuid
        assert self.writableClassActivated.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassActivated.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassActivated.from_bytes(badBytes) == False

        originalNewState = self.writableClassActivated.newState
        pollutionPayload = {
            "_stateName": "forged_state",
            "_newState": "False",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableClassActivated.update(pollutionPayload) == False
        assert self.writableClassActivated.newState == originalNewState
        assert self.writableClassActivated.readOnly == False

        corruptedDateDict = self.writableClassActivated.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassActivated.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "A" * 100_000
        self.writableClassActivated.targetClassName = largeName
        assert len(self.writableClassActivated.targetClassName) == 100_000
        assert self.writableClassActivated.isConform == True
        assert isinstance(self.writableClassActivated.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassActivated(
            id=10,
            stateName="isActive",
            oldState="False",
            newState="True",
            targetId=55,
            targetClassUuid="trusted-activated-uuid",
            targetClassName="TrustedActivatedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=304,
            eventType="classActivated",
            event="Trusted class activated event",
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
            ("targetId", 56),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassActivated(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(MainClass(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassActivated(
            stateName="isActive_identity",
            oldState="False_identity",
            newState="True_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classStateEvent_identity",
            event="class activated_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassActivated_identity",
            description="instance of class activated event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassActivated_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class activated event_identity",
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
            target = ClassActivated(readOnly=False)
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
            target = ClassActivated(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ClassActivated.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ClassActivated.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
