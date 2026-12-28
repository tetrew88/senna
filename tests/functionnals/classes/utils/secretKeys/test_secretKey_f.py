"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.differentSecretKey import *
from classes.messages.message import Message
from classes.tools.encryptionTools.encryptionTool import EncryptionTool
from classes.utils.secretKeys.secretKey import *

class Test_secretKey_f(unittest.TestCase):
    """
        functional testing class of the SecretKey

            test scenarios:
                1. Secret key used for sign and encrypt
                2. Two computers compare their keys without show them
                3. Serialization pipeline & clone
                4. Change of key
    """

    def setUp(self):
        self.secretKey = SecretKey(secretKeyValue=SecretKeyTool.create_secret_key(), readOnly=False)

    def test_scenario_sign_and_encrypt(self):
        message = Message(messageSender="kitchen", messageSubject="setLight", messageContent={"light": "on"}, readOnly=False)
        assert message.sign(self.secretKey.secretKeyValue) == True
        encryptedData = EncryptionTool.encrypt_data(message.to_bytes(), self.secretKey.secretKeyValue)

        copy = self.secretKey.clone()
        received = Message.__init_from_bytes__(EncryptionTool.decrypt_data(encryptedData, copy.secretKeyValue))
        assert received.check_signature(copy.secretKeyValue) == True

    def test_scenario_two_computers(self):
        sameKey = SecretKey(secretKeyValue=self.secretKey.secretKeyValue)
        otherKey = SecretKey(secretKeyValue=SecretKeyTool.create_secret_key())

        for key, awaitedAnswer in [(sameKey, True), (otherKey, False)]:
            received = SecretKey.__init_from_bytes__(key.to_bytes())
            assert received.secretKeyIsLoaded == False
            assert self.secretKey.is_same_secret_key(received) == awaitedAnswer

        error = DifferentSecretKey(readOnly=False)
        assert error.set_target_from_secretKey(otherKey) == True
        assert error.targetSecretKeyFingerprint == otherKey.secretKeyFingerprint
        assert otherKey.secretKeyValue not in error.to_json()

    def test_scenario_serialization_pipeline(self):
        for rebuilt in (SecretKey.__init_from_dict__(self.secretKey.to_dict()), SecretKey.__init_from_json__(self.secretKey.to_json()), SecretKey.__init_from_bytes__(self.secretKey.to_bytes())):
            assert rebuilt == self.secretKey
            assert rebuilt.checksum == self.secretKey.checksum
            assert rebuilt.secretKeyIsValid == True
            assert rebuilt.secretKeyValue == ""

            # the value is given again by the file
            rebuilt.secretKeyValue = self.secretKey.secretKeyValue
            assert rebuilt.is_same_secret_key(self.secretKey) == True

    def test_scenario_change_of_key(self):
        oldKey = self.secretKey.clone()
        assert self.secretKey.create_secret_key() == True
        assert self.secretKey.is_same_secret_key(oldKey) == False
        assert set(oldKey.diff(self.secretKey)) >= {"secretKeyFingerprint"}
        assert self.secretKey.checksum != oldKey.checksum
