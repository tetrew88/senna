"""extra import"""
import shutil
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.toolErrors.secretKeyToolErrors.secretKeyToolError import *
from classes.messages.message import Message
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonToolTests_f import *

class Test_secretKeyTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyTool

            heritage:
                CommonToolTests_f

            test scenarios:
                first start of a program, then the next ones
                secret key copied on another computer
                secret key used for sign and encrypt
                secret key changed
                many programs which create the key at the same time
                failure told by an error
    """

    coreClass = SecretKeyTool

    def setUp(self):
        self.baseData = {"id": 3401, "toolId": 104, "toolVersion": "1.0.0", "toolConfig": {"place": "home"}, "readOnly": False}

        # the common place is in a temporary folder: the real secret key of the computer is never read nor changed
        self.tempDir = tempfile.TemporaryDirectory()
        self.homePath = Path(FileTool.get_file_path(self.tempDir.name))
        homePatch = mock.patch.object(Path, "home", return_value=self.homePath)
        homePatch.start()
        self.addCleanup(self.tempDir.cleanup)
        self.addCleanup(homePatch.stop)

    def test_scenario_first_start(self):
        assert SecretKeyTool.read_secret_key() == ""

        secretKey = SecretKeyTool.create_secret_key()
        assert SecretKeyTool.save_secret_key(secretKey) == True

        for start in range(3):
            assert SecretKeyTool.read_secret_key() == secretKey
            assert SecretKeyTool.is_secret_key_file_protected() == True

    def test_scenario_copy_on_another_computer(self):
        assert SecretKeyTool.save_secret_key(SecretKeyTool.create_secret_key()) == True
        fingerprint = SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key())

        # the other computer receives the file, without its protection
        copyPath = str(self.homePath / "copy.key")
        shutil.copyfile(SecretKeyTool.get_secret_key_file_path(), copyPath)
        assert SecretKeyTool.protect_secret_key_file(copyPath) == True
        assert SecretKeyTool.is_secret_key_file_protected(copyPath) == True
        assert SecretKeyTool.get_secret_key_fingerprint(SecretKeyTool.read_secret_key(copyPath)) == fingerprint

    def test_scenario_sign_and_encrypt(self):
        assert SecretKeyTool.save_secret_key(Message.create_secret_key()) == True
        secretKey = SecretKeyTool.read_secret_key()

        message = Message(messageSender="kitchen", messageSubject="setLight", messageContent={"light": "on"}, readOnly=False)
        assert message.sign(secretKey) == True
        encryptedData = EncryptionTool.encrypt_data(message.to_bytes(), secretKey)

        received = Message.__init_from_bytes__(EncryptionTool.decrypt_data(encryptedData, SecretKeyTool.read_secret_key()))
        assert received.check_signature(SecretKeyTool.read_secret_key()) == True

    def test_scenario_change_of_secret_key(self):
        oldKey, newKey = SecretKeyTool.create_secret_key(), SecretKeyTool.create_secret_key()
        assert SecretKeyTool.save_secret_key(oldKey) == True
        encryptedData = EncryptionTool.encrypt_data(b"code of the door", oldKey)

        assert SecretKeyTool.save_secret_key(newKey) == False
        assert SecretKeyTool.save_secret_key(newKey, overwrite=True) == True
        assert SecretKeyTool.is_secret_key_file_protected() == True

        # the old data need the old key
        assert EncryptionTool.decrypt_data(encryptedData, SecretKeyTool.read_secret_key()) is None
        assert EncryptionTool.decrypt_data(encryptedData, oldKey) == b"code of the door"

    def test_scenario_many_programs(self):
        keys = [SecretKeyTool.create_secret_key() for number in range(8)]
        results = {}

        def work(secretKey):
            results[secretKey] = SecretKeyTool.save_secret_key(secretKey)

        threads = [threading.Thread(target=work, args=(secretKey,)) for secretKey in keys]

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join(30)

        # only one succeeds, and its key is the one of the file
        winners = [secretKey for secretKey in keys if results[secretKey]]
        assert len(winners) == 1
        assert SecretKeyTool.read_secret_key() == winners[0]
        assert [path.name for path in (self.homePath / ".senna").iterdir()] == ["secret.key"]

    def test_scenario_failure_told_by_an_error(self):
        secretKey = SecretKeyTool.create_secret_key()
        assert SecretKeyTool.save_secret_key(secretKey, "") == False

        error = SecretKeyToolError(secretKeyAction="save", subEvent="place not found", readOnly=False)
        assert error.set_target_from_tool(SecretKeyTool()) == True
        assert (error.targetToolName, error.secretKeyAction) == ("SecretKeyTool", "save")
        assert secretKey not in str(error)
