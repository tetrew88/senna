"""extra import"""
import ctypes
import re
from unittest import mock
import unittest

"""core imports"""
from classes.tools.passwordTools import passwordTool as toolModule
from classes.tools.passwordTools.passwordTool import *
from tests.commons.commonClassTests_u import *

class Test_passwordTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the PasswordTool

            heritage:
                CommonClassTests_u

            test list:
                creation
                check password conformity
                create and check
                known result
                accents
                is password hash old
                get system user name
                check system password
                check windows password
                check pam password
    """

    coreClass = PasswordTool

    def setUp(self):
        self.instance = PasswordTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("passwordTool", "PasswordTool", True)

        with self.assertRaises(TypeError):
            PasswordTool(toolName=1)

    def test_check_password_conformity(self):
        for password, answer in [("a" * 8, True), ("a" * 128, True), ("a" * 7, False), ("a" * 129, False), ("", False), (None, False), (b"a" * 8, False), ("\ud800" * 8, False)]:
            assert PasswordTool.check_password_conformity(password) == answer, password

    def test_create_and_check(self):
        passwordHash = PasswordTool.create_password_hash("motdepasse")
        assert re.fullmatch(r"scrypt\$15\$8\$3\$[0-9a-f]{32}\$[0-9a-f]{64}", passwordHash) is not None
        assert PasswordTool.check_password_hash_conformity(passwordHash) == True
        assert PasswordTool.check_password("motdepasse", passwordHash) == True

        for password in ["motdepassE", "motdepasse ", "", None]:
            assert PasswordTool.check_password(password, passwordHash) == False

        assert PasswordTool.create_password_hash("short") == ""
        assert PasswordTool.check_password("motdepasse", "") == False

        with mock.patch.object(PasswordTool, "compute_password_hash", return_value=b""):
            assert PasswordTool.create_password_hash("motdepasse") == ""
            assert PasswordTool.check_password("motdepasse", passwordHash) == False

    def test_known_result(self):
        # example of the document which describes scrypt (RFC 7914)
        result = PasswordTool.compute_password_hash("password", b"NaCl", 10, 8, 16)
        assert result.hex() == "fdbabe1c9d3472007856e7190d01e9fe7c6ad7cbc8237830e77376634b373162"
        assert PasswordTool.compute_password_hash("password", None, 10, 8, 16) == b""

    def test_accents(self):
        # the same letter written in two ways
        passwordHash = PasswordTool.create_password_hash("\u00e9t\u00e9 2026")
        assert PasswordTool.check_password("e\u0301te\u0301 2026", passwordHash) == True

    def test_is_password_hash_old(self):
        old = "scrypt$14$8$1$" + "ab" * 16 + "$" + "cd" * 32
        assert PasswordTool.is_password_hash_old(old) == True
        assert PasswordTool.is_password_hash_old(old.replace("$14$8$1$", "$15$8$3$")) == False
        assert PasswordTool.is_password_hash_old("bad") == False

    def test_get_system_user_name(self):
        assert PasswordTool.get_system_user_name() != ""

        with mock.patch.object(toolModule.platform, "system", return_value="Windows"), mock.patch.object(toolModule.getpass, "getuser", side_effect=["tetrew", OSError]):
            assert (PasswordTool.get_system_user_name(), PasswordTool.get_system_user_name()) == ("tetrew", "")

    def test_check_system_password(self):
        for system, name in [("Windows", "check_windows_password"), ("Linux", "check_pam_password")]:
            with mock.patch.object(PasswordTool, "get_system_user_name", return_value="senna"), mock.patch.object(toolModule.platform, "system", return_value=system), mock.patch.object(PasswordTool, name, side_effect=[True, False, OSError]) as check:
                assert [PasswordTool.check_system_password("password") for index in range(3)] == [True, False, None]

                for badPassword in ["", None, "a\0b"]:
                    assert PasswordTool.check_system_password(badPassword) is None
                assert check.call_count == 3

    def test_check_windows_password(self):
        # windows is replaced: the real accounts are never tried
        libraries = mock.Mock()

        with mock.patch.object(toolModule.ctypes, "WinDLL", libraries, create=True), mock.patch.object(toolModule.ctypes, "get_last_error", create=True, side_effect=[1326, 1327]):
            libraries.return_value.LogonUserW.side_effect = [1, 0, 0]
            assert [PasswordTool.check_windows_password("senna", "password") for index in range(3)] == [True, False, None]
            libraries.return_value.CloseHandle.assert_called_once()

    def test_check_pam_password(self):
        # the library of PAM is replaced: it asks two questions, only the hidden one receives the password
        received = []

        def authenticate(handle, flags):
            questions = [toolModule.PamMessage(2, b"Login:"), toolModule.PamMessage(1, b"Password:")]
            pointers = (ctypes.POINTER(toolModule.PamMessage) * 2)(*[ctypes.pointer(question) for question in questions])
            answers = ctypes.POINTER(toolModule.PamAnswer)()
            pam.pam_start.call_args[0][2]._obj.method(2, pointers, ctypes.pointer(answers), None)
            received.append((answers[0].text, ctypes.string_at(answers[1].text)))

            return codes.pop(0)

        system = mock.Mock()
        buffers = []

        def allocate(count, size):
            buffers.append(ctypes.create_string_buffer(count * size))

            return ctypes.addressof(buffers[-1])

        system.calloc = mock.Mock(side_effect=allocate)
        pam = mock.Mock()
        pam.pam_start.return_value = 0
        pam.pam_authenticate.side_effect = authenticate
        codes = [0, 7, 9]

        with mock.patch.object(toolModule.ctypes, "CDLL", side_effect=lambda path: system if path is None else pam), mock.patch.object(toolModule.os.path, "isfile", return_value=True):
            assert [PasswordTool.check_pam_password("senna", "mot d\u00e9") for index in range(3)] == [True, False, None]
            pam.pam_start.return_value = 1
            assert PasswordTool.check_pam_password("senna", "password") is None
        assert received == [(None, "mot d\u00e9".encode())] * 3

        with mock.patch.object(toolModule.ctypes, "CDLL", side_effect=OSError):
            assert PasswordTool.check_pam_password("senna", "password") is None
