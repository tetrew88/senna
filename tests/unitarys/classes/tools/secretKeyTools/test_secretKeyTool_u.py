"""extra import"""
import hashlib
import hmac
import stat
import unittest
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.secretKeyTools import secretKeyTool as secretKeyToolModule
from classes.tools.secretKeyTools.secretKeyTool import *
from tests.commons.commonClassTests_u import *

# secret keys only used by these tests
SECRET_KEY = "0123456789abcdef" * 4
OTHER_KEY = "fedcba9876543210" * 4

# identifiers of accounts, in the format of Windows
WINDOWS_USER = "S-1-5-21-1-2-3-1001"
OTHER_WINDOWS_USER = "S-1-5-21-1-2-3-1002"
PROTECTED_PERMISSIONS = f"O:{WINDOWS_USER}D:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;FA;;;{WINDOWS_USER})"

def create_windows_libraries():
    """
        function used for create false security functions of Windows: the tests of the windows methods work on all the systems
        (they write their answers at the received addresses, like the real ones)

            return:
                tuple (advapi32, kernel32)
    """
    def write_token(process, action, token):
        token._obj.value = 1234
        return 1

    def write_user(token, information, answer, size, neededSize):
        neededSize._obj.value = 64
        return 0 if answer is None else 1

    def write_user_text(identifier, text):
        text._obj.value = WINDOWS_USER
        return 1

    def write_descriptor(filePath, objectType, informations, owner, group, permissions, audit, descriptor):
        descriptor._obj.value = 5678
        return 0

    def write_permissions_text(descriptor, version, informations, text, size):
        text._obj.value = PROTECTED_PERMISSIONS
        return 1

    def write_new_descriptor(permissions, version, descriptor, size):
        descriptor._obj.value = 5678
        return 1

    advapi32 = mock.Mock()
    advapi32.OpenProcessToken.side_effect = write_token
    advapi32.GetTokenInformation.side_effect = write_user
    advapi32.ConvertSidToStringSidW.side_effect = write_user_text
    advapi32.GetNamedSecurityInfoW.side_effect = write_descriptor
    advapi32.ConvertSecurityDescriptorToStringSecurityDescriptorW.side_effect = write_permissions_text
    advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW.side_effect = write_new_descriptor
    advapi32.SetFileSecurityW.return_value = 1

    return advapi32, mock.Mock()

class Test_secretKeyTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the SecretKeyTool

            heritage:
                CommonClassTests_u

            attribute:
                secretKeyTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        check methods
                        key methods
                        place methods
                        file methods
                        windows methods
    """

    coreClass = SecretKeyTool

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.secretKeyTool = SecretKeyTool(
            id=1,
            toolId=10,
            toolConfig={"timeout": 5},
            readOnly=False
        )
        self.instance = self.secretKeyTool

        # the common place is in a temporary folder: the real secret key of the computer is never read nor changed
        self.tempDir = tempfile.TemporaryDirectory()
        self.homePath = Path(FileTool.get_file_path(self.tempDir.name))
        homePatch = mock.patch.object(Path, "home", return_value=self.homePath)
        homePatch.start()
        self.addCleanup(self.tempDir.cleanup)
        self.addCleanup(homePatch.stop)
        self.filePath = str(self.homePath / "clé été.key")

    def test_class_conformity(self):
        assert isinstance(self.secretKeyTool, SecretKeyTool)
        assert isinstance(self.secretKeyTool, Tool)
        assert self.secretKeyTool.isConform == True

    def test_creation(self):
        assert self.secretKeyTool.toolId == 10
        assert self.secretKeyTool.toolType == "secretKeyTool"
        assert self.secretKeyTool.toolName == "SecretKeyTool"
        assert self.secretKeyTool.toolVersion == "1.0.0"
        assert self.secretKeyTool.toolConfig == {"timeout": 5}
        assert self.secretKeyTool.classType == "SecretKeyTool"
        assert self.secretKeyTool.className == "SecretKeyTool"
        assert self.secretKeyTool.description == "instance of secret key tool"
        assert SecretKeyTool().toolId == 1
        assert SecretKeyTool().readOnly == True

        with self.assertRaises(TypeError):
            SecretKeyTool(toolId="bad")

    """check methods"""
    def test_check_secret_key_conformity(self):
        for secretKey in ("a" * 32, "é" * 40, SECRET_KEY):
            assert SecretKeyTool.check_secret_key_conformity(secretKey) == True, secretKey
        for secretKey in (None, "", "a" * 31, b"a" * 64, "\ud800" * 40):
            assert SecretKeyTool.check_secret_key_conformity(secretKey) == False

    def test_is_secret_key_file_protected(self):
        assert SecretKeyTool.is_secret_key_file_protected() == False
        assert SecretKeyTool.save_secret_key(SECRET_KEY) == True
        assert SecretKeyTool.is_secret_key_file_protected() == True

        for badPath in ("", str(self.homePath), str(self.homePath / "missing.key"), 123):
            assert SecretKeyTool.is_secret_key_file_protected(badPath) == False, badPath

    def test_is_secret_key_file_protected_on_linux_and_macos(self):
        FileTool.write_file(self.filePath, SECRET_KEY)

        # (permissions, number of the owner, awaited answer), 1000 is the number of the current user
        cases = [(0o600, 1000, True), (0o400, 1000, True), (0o600, 0, True), (0o600, 1001, False),
                 (0o640, 1000, False), (0o604, 1000, False), (0o620, 1000, False), (0o644, 1000, False), (0o666, 1000, False)]

        with mock.patch.object(platform, "system", return_value="Linux"), mock.patch.object(os, "getuid", return_value=1000, create=True), mock.patch.object(FileTool, "file_exists", return_value=True):
            for permissions, owner, awaitedAnswer in cases:
                with mock.patch.object(os, "stat", return_value=mock.Mock(st_uid=owner, st_mode=stat.S_IFREG | permissions)):
                    assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == awaitedAnswer, (oct(permissions), owner)

            with mock.patch.object(os, "stat", side_effect=PermissionError()):
                assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == False

    def test_is_secret_key_file_protected_on_windows(self):
        FileTool.write_file(self.filePath, SECRET_KEY)

        with mock.patch.object(platform, "system", return_value="Windows"), mock.patch.object(SecretKeyTool, "get_windows_user", return_value=WINDOWS_USER):
            for permissions, awaitedAnswer in [(PROTECTED_PERMISSIONS, True), (PROTECTED_PERMISSIONS + "(A;;FR;;;WD)", False), ("", False)]:
                with mock.patch.object(SecretKeyTool, "get_windows_permissions", return_value=permissions):
                    assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == awaitedAnswer

    """key methods"""
    def test_create_secret_key(self):
        secretKey = SecretKeyTool.create_secret_key()
        assert len(secretKey) == 64
        assert len(bytes.fromhex(secretKey)) == SECRET_KEY_SIZE
        assert SecretKeyTool.check_secret_key_conformity(secretKey) == True
        assert SecretKeyTool.create_secret_key() != secretKey

    def test_get_secret_key_fingerprint(self):
        fingerprint = SecretKeyTool.get_secret_key_fingerprint(SECRET_KEY)
        assert re.fullmatch(r"[0-9A-F]{4}(-[0-9A-F]{4}){3}", fingerprint) is not None
        assert SecretKeyTool.get_secret_key_fingerprint(SECRET_KEY) == fingerprint
        assert SecretKeyTool.get_secret_key_fingerprint(OTHER_KEY) != fingerprint

        # same result with python alone: the method of the standard rfc 5869
        firstKey = hmac.new(b"\x00" * 32, SECRET_KEY.encode(), hashlib.sha256).digest()
        assert fingerprint.replace("-", "") == hmac.new(firstKey, b"senna fingerprint" + b"\x01", hashlib.sha256).hexdigest()[:16].upper()

        for badKey in ("", "too short", None, b"a" * 64):
            assert SecretKeyTool.get_secret_key_fingerprint(badKey) == ""
        with mock.patch.object(secretKeyToolModule, "HKDF", side_effect=ValueError()):
            assert SecretKeyTool.get_secret_key_fingerprint(SECRET_KEY) == ""

    """place methods"""
    def test_get_secret_key_directory(self):
        assert SecretKeyTool.get_secret_key_directory() == str(self.homePath / ".senna")

        with mock.patch.object(Path, "home", side_effect=RuntimeError("no home folder")):
            assert SecretKeyTool.get_secret_key_directory() == ""

    def test_get_secret_key_file_path(self):
        assert SecretKeyTool.get_secret_key_file_path() == str(self.homePath / ".senna" / "secret.key")

        with mock.patch.object(Path, "home", side_effect=RuntimeError("no home folder")):
            assert SecretKeyTool.get_secret_key_file_path() == ""
            assert SecretKeyTool.read_secret_key() == ""
            assert SecretKeyTool.save_secret_key(SECRET_KEY) == False
            assert SecretKeyTool.create_secret_key_directory() == False

    """file methods"""
    def test_clean_secret_key(self):
        for text in (SECRET_KEY, f"\ufeff{SECRET_KEY}\r\n", f"  {SECRET_KEY}\n\n", f"\t{SECRET_KEY} "):
            assert SecretKeyTool.clean_secret_key(text) == SECRET_KEY

    def test_read_secret_key(self):
        assert SecretKeyTool.read_secret_key() == ""
        assert SecretKeyTool.save_secret_key(SECRET_KEY) == True
        assert SecretKeyTool.read_secret_key() == SECRET_KEY

        # file written by a text editor
        for content, awaitedKey in [(f"\ufeff{SECRET_KEY}\r\n".encode(), SECRET_KEY), (("é" * 32).encode(), "é" * 32), (b"too short", ""), (b"", ""),
                                    (b"\xff" * 64, ""), (b"a" * 4096, "a" * 4096), (b"a" * 4097, "")]:
            Path(self.filePath).write_bytes(content)
            assert SecretKeyTool.read_secret_key(self.filePath) == awaitedKey

        for badPath in ("", str(self.homePath), str(self.homePath / "missing.key"), 123):
            assert SecretKeyTool.read_secret_key(badPath) == "", badPath

        with mock.patch.object(BytesFileTool, "read_bytes_file", return_value=False):
            assert SecretKeyTool.read_secret_key() == ""

    def test_save_secret_key(self):
        assert SecretKeyTool.save_secret_key(SECRET_KEY) == True
        assert Path(SecretKeyTool.get_secret_key_file_path()).read_bytes() == SECRET_KEY.encode()
        assert SecretKeyTool.is_secret_key_file_protected() == True

        # an existing file is only replaced if it is asked
        assert SecretKeyTool.save_secret_key(OTHER_KEY) == False
        assert SecretKeyTool.read_secret_key() == SECRET_KEY
        assert SecretKeyTool.save_secret_key(OTHER_KEY, overwrite=True) == True
        assert SecretKeyTool.read_secret_key() == OTHER_KEY
        assert SecretKeyTool.is_secret_key_file_protected() == True

        # other place: its folder is created, not the folders above
        newPath = str(self.homePath / "new folder" / "other.key")
        assert SecretKeyTool.save_secret_key(SECRET_KEY, newPath) == True
        assert SecretKeyTool.read_secret_key(newPath) == SECRET_KEY
        assert SecretKeyTool.save_secret_key(SECRET_KEY, str(self.homePath / "missing" / "missing" / "other.key")) == False

    def test_save_secret_key_refused(self):
        for badKey in (None, "", "too short", SECRET_KEY.encode(), f" {SECRET_KEY}", f"{SECRET_KEY}\n", "a" * 4097):
            assert SecretKeyTool.save_secret_key(badKey, self.filePath) == False
        for badPath in ("", "  ", 123, str(self.homePath)):
            assert SecretKeyTool.save_secret_key(SECRET_KEY, badPath) == False, badPath
        assert SecretKeyTool.save_secret_key(SECRET_KEY, self.filePath, overwrite="yes") == False
        assert list(self.homePath.iterdir()) == []

    def test_save_secret_key_failure(self):
        # nothing stays on the disk after a failure
        for methodName, answer in [("protect_secret_key_file", {"return_value": False}), ("protect_secret_key_file", {"side_effect": OSError()}), ("put_file_in_place", {"return_value": False})]:
            with mock.patch.object(SecretKeyTool, methodName, **answer):
                assert SecretKeyTool.save_secret_key(SECRET_KEY, self.filePath) == False
            assert list(self.homePath.iterdir()) == []

    def test_create_secret_key_directory(self):
        assert SecretKeyTool.create_secret_key_directory() == True
        assert (self.homePath / ".senna").is_dir() == True
        assert SecretKeyTool.create_secret_key_directory() == True

        FileTool.write_file(self.filePath, "file")
        for badDirectory in ("", " ", 123, self.filePath, str(self.homePath / "missing" / "missing")):
            assert SecretKeyTool.create_secret_key_directory(badDirectory) == False, badDirectory

    def test_put_file_in_place(self):
        temporaryPath = str(self.homePath / "temporary")

        for overwrite, awaitedAnswer in [(False, True), (False, False), (True, True)]:
            FileTool.write_file(temporaryPath, "content")
            assert SecretKeyTool.put_file_in_place(temporaryPath, self.filePath, overwrite) == awaitedAnswer
            assert Path(temporaryPath).exists() == (not awaitedAnswer)
            assert FileTool.read_file(self.filePath) == "content"

        assert SecretKeyTool.put_file_in_place(str(self.homePath / "missing"), self.filePath, True) == False

    def test_put_file_in_place_on_each_system(self):
        with mock.patch.object(os, "rename") as rename, mock.patch.object(os, "link", create=True) as link, mock.patch.object(os, "unlink") as unlink:
            with mock.patch.object(platform, "system", return_value="Windows"):
                assert SecretKeyTool.put_file_in_place("temporary", "final") == True
            rename.assert_called_once_with("temporary", "final")
            link.assert_not_called()

            with mock.patch.object(platform, "system", return_value="Linux"):
                assert SecretKeyTool.put_file_in_place("temporary", "final") == True
            rename.assert_called_once()
            link.assert_called_once_with("temporary", "final")
            unlink.assert_called_once_with("temporary")

    def test_protect_secret_key_file(self):
        assert SecretKeyTool.protect_secret_key_file() == False
        assert SecretKeyTool.save_secret_key(SECRET_KEY) == True
        assert SecretKeyTool.protect_secret_key_file() == True

        FileTool.write_file(self.filePath, SECRET_KEY)
        assert SecretKeyTool.protect_secret_key_file(self.filePath) == True
        assert SecretKeyTool.is_secret_key_file_protected(self.filePath) == True
        assert SecretKeyTool.read_secret_key(self.filePath) == SECRET_KEY

        for badPath in ("", str(self.homePath), 123):
            assert SecretKeyTool.protect_secret_key_file(badPath) == False

    def test_protect_secret_key_file_on_each_system(self):
        FileTool.write_file(self.filePath, SECRET_KEY)

        with mock.patch.object(SecretKeyTool, "is_secret_key_file_protected", return_value=True) as check:
            with mock.patch.object(platform, "system", return_value="Linux"), mock.patch.object(os, "chmod") as chmod:
                assert SecretKeyTool.protect_secret_key_file(self.filePath) == True
                chmod.assert_called_once_with(self.filePath, 0o600)

                # the disk accepts the change and does nothing
                check.return_value = False
                assert SecretKeyTool.protect_secret_key_file(self.filePath) == False

                check.return_value = True
                chmod.side_effect = PermissionError()
                assert SecretKeyTool.protect_secret_key_file(self.filePath) == False

            with mock.patch.object(platform, "system", return_value="Windows"), mock.patch.object(SecretKeyTool, "get_windows_user", return_value=WINDOWS_USER), mock.patch.object(SecretKeyTool, "set_windows_permissions") as setPermissions:
                assert SecretKeyTool.protect_secret_key_file(self.filePath) == True
                setPermissions.assert_called_once_with(self.filePath, WINDOWS_USER)

    """windows methods"""
    def test_load_windows_libraries(self):
        with mock.patch.object(ctypes, "WinDLL", create=True) as loader:
            loader.side_effect = [mock.Mock(), mock.Mock()]
            advapi32, kernel32 = SecretKeyTool.load_windows_libraries()

        assert [call.args[0] for call in loader.call_args_list] == ["advapi32", "kernel32"]

        # an address must not be cut
        assert kernel32.GetCurrentProcess.restype is ctypes.c_void_p
        assert advapi32.OpenProcessToken.argtypes[0] is ctypes.c_void_p

    def test_get_windows_user(self):
        advapi32, kernel32 = create_windows_libraries()

        with mock.patch.object(SecretKeyTool, "load_windows_libraries", return_value=(advapi32, kernel32)):
            assert SecretKeyTool.get_windows_user() == WINDOWS_USER
            kernel32.CloseHandle.assert_called_once()
            kernel32.LocalFree.assert_called_once()

            for functionName in ("ConvertSidToStringSidW", "GetTokenInformation", "OpenProcessToken"):
                with mock.patch.object(advapi32, functionName, return_value=0):
                    assert SecretKeyTool.get_windows_user() == "", functionName

        with mock.patch.object(SecretKeyTool, "load_windows_libraries", side_effect=AttributeError("not Windows")):
            assert SecretKeyTool.get_windows_user() == ""

    def test_get_windows_permissions(self):
        advapi32, kernel32 = create_windows_libraries()

        with mock.patch.object(SecretKeyTool, "load_windows_libraries", return_value=(advapi32, kernel32)):
            assert SecretKeyTool.get_windows_permissions(self.filePath) == PROTECTED_PERMISSIONS
            assert kernel32.LocalFree.call_count == 2

            # 2: number of the error "file not found"
            for functionName, answer in [("ConvertSecurityDescriptorToStringSecurityDescriptorW", 0), ("GetNamedSecurityInfoW", 2)]:
                with mock.patch.object(advapi32, functionName, return_value=answer):
                    assert SecretKeyTool.get_windows_permissions(self.filePath) == "", functionName

        with mock.patch.object(SecretKeyTool, "load_windows_libraries", side_effect=AttributeError("not Windows")):
            assert SecretKeyTool.get_windows_permissions(self.filePath) == ""

    def test_set_windows_permissions(self):
        advapi32, kernel32 = create_windows_libraries()

        with mock.patch.object(SecretKeyTool, "load_windows_libraries", return_value=(advapi32, kernel32)):
            assert SecretKeyTool.set_windows_permissions(self.filePath, WINDOWS_USER) == True
            assert advapi32.ConvertStringSecurityDescriptorToSecurityDescriptorW.call_args.args[0] == f"D:P(A;;FA;;;SY)(A;;FA;;;BA)(A;;FA;;;{WINDOWS_USER})"
            assert advapi32.SetFileSecurityW.call_args.args[0] == self.filePath
            kernel32.LocalFree.assert_called_once()

            for functionName in ("SetFileSecurityW", "ConvertStringSecurityDescriptorToSecurityDescriptorW"):
                with mock.patch.object(advapi32, functionName, return_value=0):
                    assert SecretKeyTool.set_windows_permissions(self.filePath, WINDOWS_USER) == False, functionName

        for badUser in ("", None):
            assert SecretKeyTool.set_windows_permissions(self.filePath, badUser) == False
        with mock.patch.object(SecretKeyTool, "load_windows_libraries", side_effect=AttributeError("not Windows")):
            assert SecretKeyTool.set_windows_permissions(self.filePath, WINDOWS_USER) == False

    def test_check_windows_permissions(self):
        for permissions in (PROTECTED_PERMISSIONS, "O:BAD:P(A;;FA;;;SY)", f"O:{WINDOWS_USER}D:PAI(A;;FA;;;LA)(A;;FA;;;OW)", f"O:{WINDOWS_USER}D:(D;;FA;;;WD)(A;ID;FA;;;SY)"):
            assert SecretKeyTool.check_windows_permissions(permissions, WINDOWS_USER) == True, permissions

        # WD: everybody, BU: users of the computer, AU: users with a password
        for permissions in (PROTECTED_PERMISSIONS + "(A;;FR;;;WD)", PROTECTED_PERMISSIONS + "(A;ID;0x1200a9;;;BU)", PROTECTED_PERMISSIONS + "(A;ID;FR;;;AU)",
                            PROTECTED_PERMISSIONS + f"(A;;FR;;;{OTHER_WINDOWS_USER})", PROTECTED_PERMISSIONS.replace(f"O:{WINDOWS_USER}", f"O:{OTHER_WINDOWS_USER}"),
                            f"O:{WINDOWS_USER}", f"O:{WINDOWS_USER}D:", f"O:{WINDOWS_USER}D:NO_ACCESS_CONTROL", "", "text", None):
            assert SecretKeyTool.check_windows_permissions(permissions, WINDOWS_USER) == False, permissions
        for badUser in ("", None):
            assert SecretKeyTool.check_windows_permissions("O:BAD:P(A;;FA;;;SY)", badUser) == False
