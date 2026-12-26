"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.classEvents.classTagsEvents.classTagsEvent import *

class Test_classTagsEvent_s(unittest.TestCase):
    """
        security testing class of the ClassTagsEvent

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed tagAction/targetTag, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection on tag & target fields
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedClassTagsEvent = ClassTagsEvent(
            id=1,
            tagAction="added",
            targetTag="security_verified",
            targetId=42,
            targetClassUuid="locked-tags-uuid-1234",
            targetClassName="LockedTagsClass",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=212,
            eventType="classTagsEvent",
            event="Locked class tags event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="ClassTagsEvent",
            description="Locked class tags event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="ClassTagsEvent",
            isActive=True,
            instanceVersion=1,
            classDescription="Class tags event class",
            tags=["class", "tags", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableClassTagsEvent = ClassTagsEvent(
            id=2,
            tagAction="removed",
            targetTag="temp_tag",
            targetId=10,
            targetClassUuid="writable-tags-uuid",
            targetClassName="WritableTagsClass",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("tagAction", "removed"),
            ("targetTag", "forged_tag"),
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
                setattr(self.lockedClassTagsEvent, attrName, maliciousValue)

        attackerInstance = MainClass(id=666, className="AttackerClass", classId=99, classCode=0x666)
        assert self.lockedClassTagsEvent.set_target_from_instance(attackerInstance) == False
        assert self.lockedClassTagsEvent.targetId == 42
        assert self.lockedClassTagsEvent.tagAction == "added"
        assert self.lockedClassTagsEvent.targetTag == "security_verified"

        assert self.lockedClassTagsEvent.treat() == False
        assert self.lockedClassTagsEvent.untreat() == False

        assert self.lockedClassTagsEvent.update({
            "tagAction": "removed",
            "targetTag": "forged_tag",
            "targetId": 999,
            "readOnly": False
        }) == False
        assert self.lockedClassTagsEvent.tagAction == "added"
        assert self.lockedClassTagsEvent.targetTag == "security_verified"
        assert self.lockedClassTagsEvent.readOnly == True

        maliciousDict = self.writableClassTagsEvent.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedClassTagsEvent.from_dict(maliciousDict) == False
        assert self.lockedClassTagsEvent.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedClassTagsEvent.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedClassTagsEvent.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalEventDatetime = self.writableClassTagsEvent.eventDatetime
        originalUuid = self.writableClassTagsEvent.uuid
        originalChecksum = self.writableClassTagsEvent.checksum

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
                setattr(self.writableClassTagsEvent, attrName, forgedValue)

        assert self.writableClassTagsEvent.eventDatetime == originalEventDatetime
        assert self.writableClassTagsEvent.uuid == originalUuid
        assert self.writableClassTagsEvent.checksum == originalChecksum

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableClassTagsEvent.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableClassTagsEvent.from_bytes(badBytes) == False

        originalTagAction = self.writableClassTagsEvent.tagAction
        originalTargetTag = self.writableClassTagsEvent.targetTag
        pollutionPayload = {
            "_tagAction": "forged_action",
            "_targetTag": "forged_tag",
            "_targetId": 999,
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "HackedClassTagsEvent",
            "checksum": "forged-checksum"
        }

        assert self.writableClassTagsEvent.update(pollutionPayload) == False
        assert self.writableClassTagsEvent.tagAction == originalTagAction
        assert self.writableClassTagsEvent.targetTag == originalTargetTag
        assert self.writableClassTagsEvent.readOnly == False

        corruptedDateDict = self.writableClassTagsEvent.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE class_events;"
        assert self.writableClassTagsEvent.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeTag = "T" * 100_000
        self.writableClassTagsEvent.targetTag = largeTag
        assert len(self.writableClassTagsEvent.targetTag) == 100_000
        assert self.writableClassTagsEvent.isConform == True
        assert isinstance(self.writableClassTagsEvent.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = ClassTagsEvent(
            id=10,
            tagAction="added",
            targetTag="trusted_tag",
            targetId=55,
            targetClassUuid="trusted-tags-uuid",
            targetClassName="TrustedTagsClass",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=312,
            eventType="classTagsEvent",
            event="Trusted class tags event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]

        assert evt.checksum == trustedChecksum

        sensitiveMutations = [
            ("id", 11),
            ("tagAction", "removed"),
            ("targetTag", "spoofed_tag"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-tags-uuid"),
            ("targetClassName", "SpoofedTagsClass"),
            ("targetClassId", 13),
            ("targetClassCode", 0x999),
            ("eventId", 313),
            ("processed", True),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = ClassTagsEvent(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        attackerInstance = MainClass(id=666)
        assert secureClone.set_target_from_instance(attackerInstance) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return ClassTagsEvent(
            tagAction="_identity",
            targetTag="_identity",
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="classTagsEvent_identity",
            event="class tags event_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="ClassTagsEvent_identity",
            description="instance of class tags event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="ClassTagsEvent_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a class tags event_identity",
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
            "tagAction",
            "targetTag",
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
            target = ClassTagsEvent(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "tagAction",
            "targetTag",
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
            target = ClassTagsEvent(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            ClassTagsEvent.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = ClassTagsEvent.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
