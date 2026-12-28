"""extra import"""
import stat
import unittest
from unittest import mock

"""core imports"""
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonToolTests_s import *

class Test_secretKeyTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyTool

            heritage:
                CommonToolTests_s

            test scenarios:
                1. The file is protected before the secret key is written in it
                2. A file with too many permissions is seen, then protected
                3. The replacement of an open file protects the new one
                4. Two created keys are never the same
                5. The fingerprint does not show the secret key
                6. The common place is not in the folder of the code
                7. A link does not allow to replace another file
                8. Bad values never raise an exception
    """

    coreClass = SecretKeyTool

    def setUp(self):
        self.lockedTool = SecretKeyTool(id=1, toolId=10, toolConfig={"safeMode": True})
        self.secretKey = SecretKeyTool.create_secret_key()

        # the common place is in a temporary folder: the real secret key of the computer is never read nor changed
        self.tempDir = tempfile.TemporaryDirectory()
        self.homePath = Path(FileTool.get_file_path(self.tempDir.name))
        homePatch = mock.patch.object(Path, "home", return_value=self.homePath)
        homePatch.start()
        self.addCleanup(self.tempDir.cleanup)
        self.addCleanup(homePatch.stop)
        self.filePath = str(self.homePath / "secret.key")

    def test_security_protected_before_the_writing(self):
        contents = []
        realMethod = SecretKeyTool.protect_secret_key_file

        def protect(filePath):
            contents.append(Path(filePath).read_bytes())
            return realMethod(filePath)

        with mock.patch.object(SecretKeyTool, "protect_secret_key_file", side_effect=protect):
            assert SecretKeyTool.save_secret_key(self.secretKey, self.filePath) == True
        assert contents == [b""]

    def test_security_open_file(self):
        FileTool.write_file(self.filePath, self.secretKey)

        if platform.system() == "Windows":
            # WD: everybody can read the file
            descriptor = f"D:P(A;;FA;;;{SecretKeyTool.get_windows_user()})(A;;FR;;;WD)"
            advapi32, kernel32 = SecretKeyTool.load_windows_libraries()
            address = ctypes.c_void_p()
            assert advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW(descriptor, 1, ctypes.byref(address), None) != 0
            assert advapi32.SetFileSecurityW(self.filePath, WINDOWS_PERMISSIONS_INFORMATION, address) != 0
            kernel32.LocalFree(address)
        else:
            os.chmod(self.filePath, 0o644)

        assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == False
        assert SecretKeyTool.protect_secret_key_file(self.filePath) == True
        assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == True

        if platform.system() != "Windows":
            assert stat.S_IMODE(os.stat(self.filePath).st_mode) == 0o600

    def test_security_replacement_of_an_open_file(self):
        FileTool.write_file(self.filePath, "other content")

        if platform.system() != "Windows":
            os.chmod(self.filePath, 0o666)

        assert SecretKeyTool.save_secret_key(self.secretKey, self.filePath, overwrite=True) == True
        assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == True

        if platform.system() != "Windows":
            assert SecretKeyTool.save_secret_key(self.secretKey) == True
            assert stat.S_IMODE(os.stat(self.homePath / ".senna").st_mode) & 0o077 == 0

    def test_security_different_keys(self):
        assert len({SecretKeyTool.create_secret_key() for turn in range(1000)}) == 1000

    def test_security_fingerprint(self):
        fingerprint = SecretKeyTool.get_secret_key_fingerprint(self.secretKey)
        for group in (fingerprint, fingerprint.replace("-", "")):
            assert group.lower() not in self.secretKey
        assert fingerprint.replace("-", "").lower() not in EncryptionTool.create_encryption_key(self.secretKey).hex()

        # a close key has another fingerprint
        closeKey = self.secretKey[:-1] + ("0" if self.secretKey[-1] != "0" else "1")
        assert SecretKeyTool.get_secret_key_fingerprint(closeKey) != fingerprint
        assert self.secretKey not in str(self.lockedTool.to_dict())

    def test_security_place_outside_of_the_code(self):
        # place of the computer, only read as a text
        mock.patch.stopall()
        codeDirectory = Path(__file__).resolve().parents[5]
        assert codeDirectory not in Path(SecretKeyTool.get_secret_key_file_path()).resolve().parents

    def test_security_link(self):
        targetPath = self.homePath / "important.txt"
        targetPath.write_text("important", encoding=BYTES_ENCODING)

        try:
            os.symlink(targetPath, self.filePath)
        except OSError:
            self.skipTest("this user can not create a symbolic link")

        # the link is refused or replaced, its target never changes
        assert SecretKeyTool.save_secret_key(self.secretKey, self.filePath) == False
        assert SecretKeyTool.save_secret_key(self.secretKey, self.filePath, overwrite=True) == True
        assert targetPath.read_text(encoding=BYTES_ENCODING) == "important"
        assert Path(self.filePath).is_symlink() == False

    def test_security_bad_values(self):
        for value in (True, 1, 1.5, b"a" * 64, [], {}, object(), "\x00" * 10):
            assert SecretKeyTool.get_secret_key_fingerprint(value) == ""
            assert SecretKeyTool.read_secret_key(value) == ""
            assert SecretKeyTool.save_secret_key(value, self.filePath) == False
            assert SecretKeyTool.save_secret_key(self.secretKey, value) == False
            assert SecretKeyTool.is_secret_key_file_protected(value) == False
            assert SecretKeyTool.protect_secret_key_file(value) == False
            assert SecretKeyTool.create_secret_key_directory(value) == False
            assert SecretKeyTool.check_windows_permissions(value, value) == False
            assert SecretKeyTool.set_windows_permissions(self.filePath, value) == False

        # text which can not be written in a file: refused as a key (Windows accepts it as a name of file)
        assert SecretKeyTool.get_secret_key_fingerprint("\ud800" * 40) == ""
        assert SecretKeyTool.save_secret_key("\ud800" * 40, self.filePath) == False
        assert Path(self.filePath).exists() == False
