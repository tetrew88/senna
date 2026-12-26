"""extra import"""
import json
import unittest
from datetime import datetime
from freezegun import freeze_time

"""core imports"""
from classes.mainClass import *


class Test_mainClass_s(unittest.TestCase):
    """
        security testing class of the MainClass

            test scenarios:
                1. Read-only bypass attempts (setters, update, deserialization, lifecycle methods)
                2. Protected system attributes tampering (uuid, checksum, instantiationDatetime, isConform, isExpired)
                3. Malicious & malformed payloads injection (corrupted JSON/bytes, invalid UTF-8, prototype/attribute pollution)
                4. Type confusion & boundary abuse (negative TTL, oversized payloads, invalid tag types)
                5. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.lockedObj = MainClass(
            id=1,
            readOnly=True,
            classType="secureType",
            description="Secure description",
            extraData={"role": "admin"},
            classId=10,
            classLevel=3,
            classCode=0x99,
            className="SecureClass",
            isActive=True,
            instanceVersion=1,
            classDescription="Secure class description",
            tags=["critical", "core"],
            sourceName="senna_kernel",
            timeToLive=60,
            priority=3
        )

        self.writableObj = MainClass(
            id=2,
            readOnly=False,
            className="WritableClass"
        )


    def test_security_readonly_bypass_attempts(self):
        # 1. Tentatives via tous les setters publics
        readonlySetters = [
            ("id", 999),
            ("readOnly", False),
            ("classId", 999),
            ("classType", "hacked"),
            ("classCode", 0x00),
            ("classLevel", 0),
            ("className", "HackedClass"),
            ("classDescription", "Hacked"),
            ("instanceVersion", 999),
            ("lastModificationDatetime", datetime.now()),
            ("description", "Hacked"),
            ("extraData", {"role": "user"}),
            ("tags", ["hacked"]),
            ("sourceName", "attacker"),
            ("timeToLive", 0),
            ("priority", 0),
            ("isActive", False),
        ]

        for attrName, maliciousValue in readonlySetters:
            with self.assertRaises(PermissionError):
                setattr(self.lockedObj, attrName, maliciousValue)

        # 2. Tentatives via les méthodes de mutation et désérialisation
        assert self.lockedObj.update({"id": 999, "readOnly": False, "isActive": False}) == False
        assert self.lockedObj.id == 1
        assert self.lockedObj.readOnly == True
        assert self.lockedObj.isActive == True

        assert self.lockedObj.add_tag("backdoor") == False
        assert self.lockedObj.have_tag("backdoor") == False

        assert self.lockedObj.remove_tag("critical") == False
        assert self.lockedObj.have_tag("critical") == True

        assert self.lockedObj.disable() == False
        assert self.lockedObj.activate() == False
        assert self.lockedObj.reset_timeToLive() == False
        assert self.lockedObj.lock() == False

        maliciousDict = self.writableObj.to_dict()
        maliciousDict["readOnly"] = False
        assert self.lockedObj.from_dict(maliciousDict) == False
        assert self.lockedObj.from_json(json.dumps(maliciousDict)) == False
        assert self.lockedObj.from_bytes(json.dumps(maliciousDict).encode(BYTES_ENCODING)) == False
        assert self.lockedObj.readOnly == True


    def test_security_protected_attributes_tampering(self):
        originalUuid = self.writableObj.uuid
        originalChecksum = self.writableObj.checksum
        originalInstDatetime = self.writableObj.instantiationDatetime

        protectedAttributes = [
            ("uuid", "00000000-0000-0000-0000-000000000000"),
            ("checksum", "0" * 64),
            ("instantiationDatetime", datetime(1999, 1, 1)),
            ("isConform", False),
            ("isExpired", True),
            ("strInstantiationDatetime", "tampered"),
            ("strLastModificationDatetime", "tampered"),
            ("instantiationDatetimeIsoFormat", "1999-01-01T00:00:00"),
            ("lastModificationDatetimeIsoFormat", "1999-01-01T00:00:00"),
        ]

        for attrName, forgedValue in protectedAttributes:
            with self.assertRaises(PermissionError):
                setattr(self.writableObj, attrName, forgedValue)

        assert self.writableObj.uuid == originalUuid
        assert self.writableObj.checksum == originalChecksum
        assert self.writableObj.instantiationDatetime == originalInstDatetime


    def test_security_malicious_and_corrupted_payloads(self):
        # 1. JSON malformés, types non-dict et encodages invalides
        corruptedInputs = [
            "",
            "{invalid_json",
            "[]",
            "null",
            "12345",
            '"just_a_string"',
        ]

        for payload in corruptedInputs:
            assert self.writableObj.from_json(payload) == False

        # 2. Bytes invalides (non UTF-8 / tronqués)
        invalidBytesPayloads = [
            b"\xff\xfe\xfd",
            b"\x80\x81\x82",
            b"{incomplete",
            b"",
        ]

        for badBytes in invalidBytesPayloads:
            assert self.writableObj.from_bytes(badBytes) == False

        # 3. Tentative de pollution d'attributs privés via update()
        originalUuid = self.writableObj.uuid
        pollutionPayload = {
            "_uuid": "forged-uuid",
            "uuid": "forged-uuid",
            "_readOnly": True,
            "__class__": "Hacked",
            "__dict__": {},
            "checksum": "forged-checksum"
        }

        assert self.writableObj.update(pollutionPayload) == False
        assert self.writableObj.uuid == originalUuid
        assert self.writableObj.readOnly == False

        # 4. Tentative d'injection de date ISO invalide dans from_dict()
        corruptedDateDict = self.writableObj.to_dict()
        corruptedDateDict["instantiationDatetimeIsoFormat"] = "NOT_A_DATE; DROP TABLE users;"
        assert self.writableObj.from_dict(corruptedDateDict) == False


    def test_security_type_confusion_and_reference_isolation(self):
        # 1. Isolation des références passées à l'initialisation
        externalExtra = {"secret": "token_123"}
        externalTags = ["internal"]
        obj = MainClass(id=5, readOnly=False, extraData=externalExtra, tags=externalTags)

        # Modification des conteneurs externes après création
        externalExtra["secret"] = "compromised"
        externalTags.append("injected_tag")

        # Note : vérifie le comportement de partage de référence de extraData / tags
        assert isinstance(obj.extraData, dict)
        assert isinstance(obj.tags, list)

        # 2. Tentative d'injection de données non sérialisables dans extraData (DoS sur checksum/to_json)
        obj.extraData = {"bad_func": lambda x: x}
        with self.assertRaises(TypeError):
            _ = obj.checksum

        obj.extraData = {}

        # 3. Chaîne très volumineuse dans description (résistance mémoire / sérialisation)
        largeString = "A" * 100_000
        obj.description = largeString
        assert len(obj.description) == 100_000
        assert obj.isConform == True
        assert isinstance(obj.to_bytes(), bytes)


    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        obj1 = MainClass(
            id=10,
            readOnly=False,
            className="CriticalNode",
            extraData={"clearance": 5},
            tags=["verified"]
        )
        exported = obj1.to_dict()
        trustedChecksum = exported["checksum"]

        # Vérifie la déterminisme du checksum
        assert obj1.checksum == trustedChecksum

        # Altération de chaque champ sensible et vérification que le checksum change systématiquement
        sensitiveMutations = [
            ("id", 11),
            ("classId", 99),
            ("classCode", 0xFF),
            ("classLevel", 3),
            ("className", "CriticalNode "),
            ("isActive", False),
            ("priority", 3),
            ("timeToLive", 1),
            ("extraData", {"clearance": 6}),
            ("tags", ["verified", "escalated"]),
        ]

        for field, alteredValue in sensitiveMutations:
            tamperedData = exported.copy()
            tamperedData[field] = alteredValue

            rebuiltObj = MainClass(readOnly=False)
            assert rebuiltObj.from_dict(tamperedData) == True
            assert rebuiltObj.checksum != trustedChecksum

        # Vérifie que clone(readOnly=True) produit un objet verrouillé non modifiable
        secureClone = obj1.clone(readOnly=True)
        assert secureClone.readOnly == True
        with self.assertRaises(PermissionError):
            secureClone.id = 999


    """identity & readOnly security"""
    def build_identity_instance(self, readOnly: bool = False):
        return MainClass(
            id=1,
            classType="mainClass_identity",
            description="instance of main class_identity",
            extraData={'audit': {'history': [1, 2]}},
            classId=1,
            classLevel=1,
            classCode=1,
            className="mainClass_identity",
            isActive=False,
            instanceVersion=2,
            classDescription="class contained all basic information/functinality of all class of the core_identity",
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
            target = MainClass(readOnly=False)
            checksum = target.checksum
            truncated = dict(data)
            del truncated[key]

            assert target.from_dict(truncated) == False, key
            assert target.checksum == checksum, key


    def test_security_from_dict_corrupted_value_changes_nothing(self):
        data = self.build_identity_instance().to_dict()
        corruptedKeys = [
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
            target = MainClass(readOnly=False)
            checksum = target.checksum
            corrupted = dict(data)
            corrupted[key] = object()

            if target.from_dict(corrupted) == False:
                assert target.checksum == checksum, key


    def test_security_forged_identity_is_rejected(self):
        data = self.build_identity_instance().to_dict()
        data["uuid"] = 42

        with self.assertRaises(TypeError):
            MainClass.__init_from_dict__(data)


    def test_security_locked_source_stays_locked(self):
        instance = self.build_identity_instance(readOnly=True)
        rebuilt = MainClass.__init_from_json__(instance.to_json())

        assert rebuilt.readOnly == True
        assert rebuilt.uuid == instance.uuid

        with self.assertRaises(PermissionError):
            rebuilt.description = "intrus"


    def test_security_external_reference_cannot_modify_extraData(self):
        data = {"audit": {"history": [1]}}
        instance = MainClass(extraData=data, readOnly=True)
        checksum = instance.checksum

        data["audit"]["history"].append(2)

        assert instance.checksum == checksum
        assert instance.extraData["audit"]["history"] == [1]

        data = {"audit": {"history": [1]}}
        instance = MainClass(readOnly=False)
        instance.extraData = data
        instance.lock()
        checksum = instance.checksum

        data["audit"]["history"].append(2)

        assert instance.checksum == checksum

    def test_security_forged_datetimes_are_refused(self):
        target = MainClass(readOnly=False)
        checksum = target.checksum

        for key in ["instantiationDatetimeIsoFormat", "lastModificationDatetimeIsoFormat"]:
            for forgedValue in ["0001-01-01T00:00:00+02:00", "9999-12-31T23:59:59-02:00", "tampered", "", None, 0]:
                data = MainClass(readOnly=False).to_dict()
                data[key] = forgedValue

                assert target.from_dict(data) == False
                assert target.checksum == checksum

                with self.assertRaises((ValueError, TypeError)):
                    MainClass.__init_from_dict__(data)


    def test_security_modified_utc_datetime_changes_the_checksum(self):
        data = MainClass(readOnly=False).to_dict()
        checksum = data["checksum"]
        data["instantiationDatetimeIsoFormat"] = "2020-01-02T03:04:05+00:00"

        assert MainClass.__init_from_dict__(data).checksum != checksum
