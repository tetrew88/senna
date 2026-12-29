"""extra import"""
import ctypes
from unittest import mock
import unittest

"""core imports"""
from classes.tools.userTools import userTool as toolModule
from classes.tools.userTools.userTool import *
from tests.commons.commonClassTests_u import *

class Test_userTool_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the UserTool

            heritage:
                CommonClassTests_u

            test list:
                creation
                check user name conformity
                check user address conformity
                get user name key
                token
                get system user name
                check system password
                check windows password
                check pam password
    """

    coreClass = UserTool

    def setUp(self):
        self.instance = UserTool(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.toolType, self.instance.toolName, self.instance.isConform) == ("userTool", "UserTool", True)

        with self.assertRaises(TypeError):
            UserTool(toolName=1)

    def test_check_user_name_conformity(self):
        for name, answer in [("", True), ("tetrew", True), ("L\u00e9a B", True), ("a" * 32, True), ("a" * 33, False), (" tetrew", False), ("a\n", False), (None, False), (b"tetrew", False)]:
            assert UserTool.check_user_name_conformity(name) == answer, name

    def test_check_user_address_conformity(self):
        for address, answer in [("", True), ("home", True), ("a" * 200, True), ("a" * 201, False), (None, False)]:
            assert UserTool.check_user_address_conformity(address) == answer, address

    def test_get_user_name_key(self):
        assert UserTool.get_user_name_key("Tetrew") == UserTool.get_user_name_key("tetrew") == "tetrew"
        assert UserTool.get_user_name_key("L\u00c9A") == UserTool.get_user_name_key("le\u0301a")
        assert UserTool.get_user_name_key("a\n") == UserTool.get_user_name_key(None) == ""

    def test_token(self):
        assert len({UserTool.create_session_token() for index in range(100)}) == 100
        assert UserTool.get_token_fingerprint("") == UserTool.get_token_fingerprint(None) == ""
        assert UserTool.get_token_fingerprint("\ud800") != ""

        for token, answer in [("", True), ("a" * 200, True), ("a" * 201, False), (None, False)]:
            assert UserTool.check_token_conformity(token) == answer, token

    def test_get_system_user_name(self):
        assert UserTool.get_system_user_name() != ""

        with mock.patch.object(toolModule.platform, "system", return_value="Windows"), mock.patch.object(toolModule.getpass, "getuser", side_effect=["tetrew", OSError]):
            assert (UserTool.get_system_user_name(), UserTool.get_system_user_name()) == ("tetrew", "")

    def test_check_system_password(self):
        for system, name in [("Windows", "check_windows_password"), ("Linux", "check_pam_password")]:
            with mock.patch.object(UserTool, "get_system_user_name", return_value="senna"), mock.patch.object(toolModule.platform, "system", return_value=system), mock.patch.object(UserTool, name, side_effect=[True, False, OSError]) as check:
                assert [UserTool.check_system_password("password") for index in range(3)] == [True, False, None]

                for badPassword in ["", None, "a\0b"]:
                    assert UserTool.check_system_password(badPassword) is None
                assert check.call_count == 3

    def test_check_windows_password(self):
        # windows is replaced: the real accounts are never tried
        libraries = mock.Mock()

        with mock.patch.object(toolModule.ctypes, "WinDLL", libraries, create=True), mock.patch.object(toolModule.ctypes, "get_last_error", create=True, side_effect=[1326, 1327]):
            libraries.return_value.LogonUserW.side_effect = [1, 0, 0]
            assert [UserTool.check_windows_password("senna", "password") for index in range(3)] == [True, False, None]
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
            assert [UserTool.check_pam_password("senna", "mot d\u00e9") for index in range(3)] == [True, False, None]
            pam.pam_start.return_value = 1
            assert UserTool.check_pam_password("senna", "password") is None
        assert received == [(None, "mot d\u00e9".encode())] * 3

        with mock.patch.object(toolModule.ctypes, "CDLL", side_effect=OSError):
            assert UserTool.check_pam_password("senna", "password") is None
