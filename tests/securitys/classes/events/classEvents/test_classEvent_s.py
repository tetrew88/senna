"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classEvent import *

class Test_classEvent_s(unittest.TestCase):
    """
        security testing class of the ClassEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassEvent = ClassEvent(
            id=1,
            targetId=42,
            targetClassUuid="locked-target-uuid-1234",
            targetClassName="LockedTargetClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=200,
            eventType="classEvent",
            event="Locked class event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassEvent",
            description="Locked class event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Class event base class",
            tags=["class", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassEvent = ClassEvent(
            id=2,
            targetId=10,
            targetClassUuid="writable-target-uuid",
            targetClassName="WritableTargetClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

        
    def test_security_readonly_bypass_attempts(self):
        # 1. Tentatives via tous les setters publics spécifiques à ClassEvent
        readonlySetters = [
            ("id", 999),
            ("targetId", 999),
            ("targetClassUuid", "forged-uuid"),
            ("targetClassName", "ForgedClass"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedClassEvent, attrName, maliciousValue)

        # 2. Tentative de modification de la cible via set_target_from_instance()
        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassEvent.targetId == 42
        assert self.lockedClassEvent.targetClassName == "LockedTargetClass"

        # 3. Tentatives via update() et désérialisation
        assert self.lockedClassEvent.update({
            "targetId": 999,
            "targetClassName": "ForgedClass",
            "readOnly": False
        }) == False
        assert self.lockedClassEvent.targetId == 42
        assert self.lockedClassEvent.readOnly == True

        maliciousDict = self.writableClassEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassEvent.from_dict(maliciousDict) == False
        assert self.lockedClassEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassEvent.readOnly == True


    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassEvent.eventDatetime
        originalUuid = self.writableClassEvent.uuid
        originalChecksum = self.writableClassEvent.checksum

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
                setattr(self.writableClassEvent, attrName, forgedValue)

        assert self.writableClassEvent.eventDatetime == originalEventDatetime
        assert self.writableClassEvent.uuid == originalUuid
        assert self.writableClassEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassEvent.from_bytes(badBytes) == False

        originalTargetId = self.writableClassEvent.targetId
        pollutionPayload = {
            "_targetId": 999,
            "_targetClassUuid": "forged-uuid",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassEvent",
            "checksum": "forged-checksum"
        }

        assert self.writableClassEvent.update(pollutionPayload) == False
        assert self.writableClassEvent.targetId == originalTargetId
        assert self.writableClassEvent.readOnly == False

        corruptedDateDict = self.writableClassEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeName = "C" * 100_000
        self.writableClassEvent.targetClassName = largeName
        assert len(self.writableClassEvent.targetClassName) == 100_000
        assert self.writableClassEvent.isConform == True
        assert isinstance(self.writableClassEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassEvent(
            id=10,
            targetId=55,
            targetClassUuid="trusted-target-uuid",
            targetClassName="TrustedClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=300,
            eventType="classEvent",
            event="Trusted class event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        # Altération de chaque champ spécifique à ClassEvent et vérification que le checksum change
        sensitiveMutations = [
            ("id", 11),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-target-uuid"),
            ("targetClassName", "SpoofedClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 301),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassEvent(
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classEvent_identity",
            event="class event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassEvent_identity",
            description="instance of class event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class event of the core_identity",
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
            target = ClassEvent(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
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
            target = ClassEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ClassEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ClassEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
