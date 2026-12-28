"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.secretKeys.secretKey import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "0123456789abcdef" * 4
OTHER_KEY = "fedcba9876543210" * 4

class Test_secretKey_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SecretKey

            heritage:
                CommonClassTests_u

            test list:
                creation
                properties
                check of each attribute
                create_secret_key
                is_same_secret_key
                restore_informations
                update
                to_dict, from_dict
                __str__
                clone
    """

    coreClass = SecretKey

    def setUp(self):
        self.instance = SecretKey(secretKeyValue=SECRET_KEY, id=1, readOnly=False, description="testDescription", tags=["secretTag"], timeToLive=60, priority=2)
        self.fingerprint = SecretKeyTool.get_secret_key_fingerprint(SECRET_KEY)

    def test_creation(self):
        assert self.instance.id == 1
        assert self.instance.secretKeyValue == SECRET_KEY
        assert self.instance.secretKeyFingerprint == self.fingerprint
        assert self.instance.secretKeyIsValid == True
        assert self.instance.secretKeyIsLoaded == True
        assert self.instance.isConform == True

        emptyInstance = SecretKey()
        assert emptyInstance.classType == emptyInstance.className == "SecretKey"
        assert emptyInstance.readOnly == True
        assert emptyInstance.secretKeyFingerprint == ""
        assert emptyInstance.secretKeyIsValid == False
        assert emptyInstance.secretKeyIsLoaded == False
        assert emptyInstance.isConform == True

        # too short: the class is conform, but the key can not be used
        shortInstance = SecretKey(secretKeyValue="too short")
        assert shortInstance.isConform == True
        assert (shortInstance.secretKeyIsLoaded, shortInstance.secretKeyIsValid, shortInstance.secretKeyFingerprint) == (True, False, "")

        for badValue in (None, 123, SECRET_KEY.encode()):
            with self.assertRaises(TypeError):
                SecretKey(secretKeyValue=badValue)

    def test_secretKeyValue(self):
        version = self.instance.instanceVersion
        self.instance.secretKeyValue = OTHER_KEY
        assert self.instance.secretKeyValue == OTHER_KEY
        assert self.instance.secretKeyFingerprint == SecretKeyTool.get_secret_key_fingerprint(OTHER_KEY)
        assert self.instance.instanceVersion == version + 1

        with self.assertRaises(TypeError):
            self.instance.secretKeyValue = 123
        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.secretKeyValue = SECRET_KEY
        assert self.instance.secretKeyValue == OTHER_KEY

    def test_readOnly_properties(self):
        for attrName in ["secretKeyFingerprint", "secretKeyIsValid", "secretKeyIsLoaded"]:
            with self.assertRaises(PermissionError):
                setattr(self.instance, attrName, getattr(self.instance, attrName))

    def test_check_methods(self):
        assert self.instance.check_attributes_conformity() == True

        for attrName, badValue in [("secretKeyValue", 123), ("secretKeyFingerprint", 123), ("secretKeyIsValid", "bad")]:
            validValue = getattr(self.instance, attrName)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == True
            setattr(self.instance, f"_{attrName}", badValue)
            assert getattr(self.instance, f"check_{attrName}_conformity")() == False
            assert self.instance.check_attributes_conformity() == False
            assert self.instance.to_dict() == {}
            assert str(self.instance) == "class not conform"
            assert self.instance.clone() == False
            setattr(self.instance, f"_{attrName}", validValue)

        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_create_secret_key(self):
        assert self.instance.create_secret_key() == True
        assert self.instance.secretKeyValue != SECRET_KEY
        assert self.instance.secretKeyIsValid == True
        assert self.instance.secretKeyFingerprint != self.fingerprint

        createdValue = self.instance.secretKeyValue
        self.instance.lock()
        assert self.instance.create_secret_key() == False
        assert self.instance.secretKeyValue == createdValue

    def test_is_same_secret_key(self):
        assert self.instance.is_same_secret_key(SecretKey(secretKeyValue=SECRET_KEY)) == True

        # the value is not needed
        assert self.instance.is_same_secret_key(SecretKey.__init_from_dict__(self.instance.to_dict())) == True

        for other in (SecretKey(secretKeyValue=OTHER_KEY), SecretKey(), SECRET_KEY, self.fingerprint, None):
            assert self.instance.is_same_secret_key(other) == False
        assert SecretKey().is_same_secret_key(SecretKey()) == False

    def test_restore_informations(self):
        data = {"secretKeyFingerprint": self.fingerprint, "secretKeyIsValid": True}

        for key, badValue in [("secretKeyFingerprint", 123), ("secretKeyIsValid", "bad")]:
            with self.assertRaises(TypeError):
                self.instance.restore_informations(data | {key: badValue})
        with self.assertRaises(KeyError):
            self.instance.restore_informations({})

        # same key: the value is kept
        assert self.instance.restore_informations(data) == True
        assert self.instance.secretKeyValue == SECRET_KEY

        # other key: the value would be wrong
        assert self.instance.restore_informations(data | {"secretKeyFingerprint": SecretKeyTool.get_secret_key_fingerprint(OTHER_KEY)}) == True
        assert self.instance.secretKeyValue == ""

        shortInstance = SecretKey(secretKeyValue="too short", readOnly=False)
        assert shortInstance.restore_informations({"secretKeyFingerprint": "", "secretKeyIsValid": False}) == True
        assert shortInstance.secretKeyValue == ""

    def test_update(self):
        assert self.instance.update({"secretKeyValue": OTHER_KEY}) == True
        assert self.instance.secretKeyValue == OTHER_KEY
        assert self.instance.update({"description": "updated"}) == True
        assert self.instance.description == "updated"
        assert self.instance.update({"secretKeyFingerprint": "forged"}) == False
        assert self.instance.update("bad") == False
        assert self.instance.secretKeyValue == OTHER_KEY

        self.instance.lock()
        assert self.instance.update({"secretKeyValue": SECRET_KEY}) == False

    def test_to_dict_and_from_dict(self):
        exported = self.instance.to_dict()
        assert exported["secretKeyFingerprint"] == self.fingerprint
        assert exported["secretKeyIsValid"] == True
        assert "secretKeyValue" not in exported
        assert "checksum" not in self.instance.to_dict(excludeChecksum=True)

        rebuilt = SecretKey(readOnly=False)
        assert rebuilt.from_dict(exported) == True
        assert rebuilt == self.instance
        assert rebuilt.secretKeyIsLoaded == False

        # a bad data changes nothing, the value is kept
        for badData in (exported | {"id": "bad"}, exported | {"secretKeyFingerprint": 123}, exported | {"secretKeyFingerprint": "forged", "id": "bad"}, {}, "bad"):
            assert self.instance.from_dict(badData) == False
            assert self.instance.secretKeyValue == SECRET_KEY
            assert self.instance.secretKeyFingerprint == self.fingerprint

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(exported) == False
        self.instance.lock()
        assert self.instance.from_dict(exported) == False

        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        for text in [f"secretKeyFingerprint: {self.fingerprint}", "secretKeyIsValid: True", "secretKeyIsLoaded: True"]:
            assert text in str(self.instance)
        assert SECRET_KEY not in str(self.instance)

    def test_clone(self):
        for readOnly in (None, True, False):
            clone = self.instance.clone(readOnly)
            assert clone.secretKeyValue == SECRET_KEY
            assert clone.secretKeyFingerprint == self.fingerprint
            assert clone.uuid != self.instance.uuid
