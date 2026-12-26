"""extra import"""
import json
import unittest
"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.events.folderEvents.folderSerializationEvents.folderSerialized import *

class Test_folderSerialized_s(unittest.TestCase):
    """
        security testing class of the FolderSerialized

            test scenarios:
                1. Read-only bypass attempts (setters, set_target_from_instance, update, deserialization)
                2. Protected event & system attributes tampering
                3. Malicious & malformed payloads injection (spoofed format/target data, corrupted JSON/bytes)
                4. Boundary & oversized payload resilience
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedEventSerialized = FolderSerialized(
            id=1,
            serializationFormat="json",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=42,
            targetClassUuid="locked-serialized-uuid-1234",
            targetClassName="LockedSerializedFolder",
            targetClassId=10,
            targetClassCode=0x100,
            eventId=209,
            eventType="folderSerialized",
            event="Locked folder serialized event",
            subEvent="securityAudit",
            eventDatetime=datetime.now(),
            eventCode=200,
            eventLevel=3,
            processed=False,
            readOnly=True,
            classType="FolderSerialized",
            description="Locked folder serialized event",
            extraData={"audit": True},
            classId=15,
            classLevel=3,
            classCode=0x150,
            className="FolderSerialized",
            isActive=True,
            instanceVersion=1,
            classDescription="Folder serialized event class",
            tags=["folder", "serialized", "security"],
            sourceName="senna_kernel",
            timeToLive=600,
            priority=3
        )

        self.writableEventSerialized = FolderSerialized(
            id=2,
            serializationFormat="dict",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=10,
            targetClassUuid="writable-serialized-uuid",
            targetClassName="WritableSerializedFolder",
            targetClassId=5,
            targetClassCode=0x50,
            readOnly=False
        )

    def test_security_readonly_bypass_attempts(self):
        readonlySetters = [
            ("id", 999),
            ("serializationFormat", "bytes"),
            ("targetFolderPath", "forged/path"),
            ("targetFolderName", "forged"),
            ("targetFolderSize", 999),
            ("targetFolderFileCount", 999),
            ("targetId", 999),
            ("targetClassUuid", "forged-target-uuid"),
            ("targetClassName", "ForgedFolder"),
            ("targetClassId", 999),
            ("targetClassCode", 0x999),
            ("eventType", "forgedType"),
            ("processed", True),
            ("readOnly", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedEventSerialized, attrName, maliciousValue)

        attackerInstance = Folder(id=666, className="AttackerFolder", classId=99, classCode=0x666)
        assert self.lockedEventSerialized.set_target_from_instance(attackerInstance) == False
        assert self.lockedEventSerialized.set_target_from_folder(attackerInstance) == False
        assert self.lockedEventSerialized.targetFolderSize == 100
        assert self.lockedEventSerialized.targetId == 42
        assert self.lockedEventSerialized.serializationFormat == "json"

        assert self.lockedEventSerialized.treat() == False
        assert self.lockedEventSerialized.untreat() == False
        assert self.lockedEventSerialized.update({"serializationFormat": "bytes", "readOnly": False}) == False
        assert self.lockedEventSerialized.readOnly == True

        maliciousDict = self.writableEventSerialized.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedEventSerialized.from_dict(maliciousDict) == False
        assert self.lockedEventSerialized.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedEventSerialized.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedEventSerialized.readOnly == True

    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableEventSerialized.uuid
        originalChecksum = self.writableEventSerialized.checksum

        for attrName, forgedValue in [
            ("eventDatetime", datetime(1999, 1, 1)),
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("isConform", False),
            ("isExpired", True),
        ]:
            with self.assertRaises(PermissionError):
                setattr(self.writableEventSerialized, attrName, forgedValue)

        assert self.writableEventSerialized.uuid == originalUuid
        assert self.writableEventSerialized.checksum == originalChecksum

        
    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableEventSerialized.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableEventSerialized.from_bytes(badBytes) == False

        originalFormat = self.writableEventSerialized.serializationFormat
        pollutionPayload = {
            "_serializationFormat": "malicious_bin",
            "_uuid": "forged-uuid",
            "_readOnly": True,
            "checksum": "forged-checksum"
        }

        assert self.writableEventSerialized.update(pollutionPayload) == False
        assert self.writableEventSerialized.serializationFormat == originalFormat
        assert self.writableEventSerialized.readOnly == False

        corruptedDateDict = self.writableEventSerialized.to_dict()
        corruptedDateDict["eventDatetimeIsoFormat"] = "INVALID_ISO; DROP TABLE events;"
        assert self.writableEventSerialized.from_dict(corruptedDateDict) == False

    def test_security_oversized_payload_resilience(self):
        largeFormat = "F" * 100_000
        self.writableEventSerialized.serializationFormat = largeFormat
        assert len(self.writableEventSerialized.serializationFormat) == 100_000
        assert self.writableEventSerialized.isConform == True
        assert isinstance(self.writableEventSerialized.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        evt = FolderSerialized(
            id=10,
            serializationFormat="json",
            targetFolderPath="data/reports",
            targetFolderName="reports",
            targetFolderSize=100,
            targetFolderFileCount=12,
            targetId=55,
            targetClassUuid="trusted-serialized-uuid",
            targetClassName="TrustedSerializedFolder",
            targetClassId=12,
            targetClassCode=0x120,
            eventId=309,
            eventType="folderSerialized",
            event="Trusted folder serialized event",
            readOnly=False
        )
        exported = evt.to_dict()
        trustedChecksum = exported["checksum"]
        assert evt.checksum == trustedChecksum

        for field, alteredValue in [
            ("id", 11),
            ("serializationFormat", "bytes"),
            ("targetFolderSize", 101),
            ("targetFolderName", "spoofed"),
            ("targetId", 56),
            ("targetClassUuid", "spoofed-serialized-uuid"),
            ("processed", True),
        ]:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltEvt = FolderSerialized(readOnly=False)
            assert rebuiltEvt.from_dict(tamperedData) == True
            assert rebuiltEvt.checksum != trustedChecksum

        secureClone = evt.clone(readOnly=True)
        assert secureClone.readOnly == True
        assert secureClone.set_target_from_instance(Folder(id=666)) == False


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return FolderSerialized(
            serializationFormat="json_identity",
            targetFolderPath="_identity",
            targetFolderName="_identity",
            targetFolderSize=1,
            targetFolderFileCount=1,
            targetId=1,
            targetClassUuid="_identity",
            targetClassName="_identity",
            targetClassId=1,
            targetClassCode=1,
            eventId=1,
            eventType="folderSerializationEvent_identity",
            event="folder serialized_identity",
            subEvent="_identity",
            eventDatetime=datetime(2025, 6, 15, 8, 30),
            eventCode=1,
            eventLevel=1,
            processed=True,
            id=1,
            classType="FolderSerialized_identity",
            description="instance of folder serialized event_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="FolderSerialized_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of a folder serialized event_identity",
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
            "serializationFormat",
            "targetFolderPath",
            "targetFolderName",
            "targetFolderSize",
            "targetFolderFileCount",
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
            target = FolderSerialized(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
            "serializationFormat",
            "targetFolderPath",
            "targetFolderName",
            "targetFolderSize",
            "targetFolderFileCount",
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
            target = FolderSerialized(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            FolderSerialized.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = FolderSerialized.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"
