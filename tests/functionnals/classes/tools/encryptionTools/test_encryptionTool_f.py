"""extra import"""
import os
import tempfile
import threading
import unittest

"""core imports"""
from classes.events.errors.toolErrors.encryptionToolErrors.encryptionToolError import *
from classes.messages.message import Message
from classes.tools.encryptionTools.encryptionTool import *
from tests.commons.commonToolTests_f import *

class Test_encryptionTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the EncryptionTool

            heritage:
                CommonToolTests_f

            test scenarios:
                message hidden during its travel, then read by the program which knows the key
                encrypted data kept in a file
                big data
                many threads at the same time
                failure told by an error
    """

    coreClass = EncryptionTool

    def setUp(self):
        self.baseData = {"id": 3301, "toolId": 103, "toolVersion": "1.0.0", "toolConfig": {"method": "ChaCha20-Poly1305"}, "readOnly": False}
        self.secretKey = Message.create_secret_key()

    def test_scenario_message(self):
        message = Message(messageSender="kitchen", messageSubject="setLight", messageContent={"light": "on"}, readOnly=False)
        assert message.sign(self.secretKey) == True
        encryptedData = EncryptionTool.encrypt_data(message.to_bytes(), self.secretKey)

        received = Message.__init_from_bytes__(EncryptionTool.decrypt_data(encryptedData, self.secretKey))
        assert received == message
        assert received.check_signature(self.secretKey) == True

    def test_scenario_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "secret.bin")

            with open(path, "wb") as file:
                file.write(EncryptionTool.encrypt_data(b"code of the door", self.secretKey))

            with open(path, "rb") as file:
                assert EncryptionTool.decrypt_data(file.read(), self.secretKey) == b"code of the door"

    def test_scenario_big_data(self):
        data = os.urandom(5000000)
        assert EncryptionTool.decrypt_data(EncryptionTool.encrypt_data(data, self.secretKey), self.secretKey) == data

    def test_scenario_many_threads(self):
        results = []

        def work(number):
            data = str(number).encode()
            results.append(all(EncryptionTool.decrypt_data(EncryptionTool.encrypt_data(data, self.secretKey), self.secretKey) == data for turn in range(50)))

        threads = [threading.Thread(target=work, args=(number,)) for number in range(8)]

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join(30)

        assert results == [True] * 8

    def test_scenario_failure_told_by_an_error(self):
        tool = EncryptionTool()
        assert EncryptionTool.decrypt_data(b"light on", self.secretKey) is None

        error = EncryptionToolError(encryptionAction="decrypt", subEvent="data not encrypted", readOnly=False)
        assert error.set_target_from_tool(tool) == True
        assert (error.targetToolName, error.encryptionAction) == ("EncryptionTool", "decrypt")
        assert self.secretKey not in str(error)
