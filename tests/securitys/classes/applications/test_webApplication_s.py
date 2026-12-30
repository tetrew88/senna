"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testWebs import *

@unittest.skipIf(WEB_IS_TESTABLE == False, WEB_MISSING_TEXT)
class Test_webApplication_s(WebTests, unittest.TestCase):
    """
        security testing class of the WebApplication

            test list:
                closed by default
                password never written in a file
                without password file, nobody enters
    """

    def setUp(self):
        WebTests.setUp(self)
        self.webDirectory = os.path.join(self.directory, "web")
        os.makedirs(os.path.join(self.webDirectory, APPLICATION_DATA_FOLDER_NAME))
        self.instance = WebApplication(applicationDirectory=self.webDirectory, applicationName="web", readOnly=False)

    def test_security_closed_by_default(self):
        assert self.instance.create_server().serverIsOpen == False

    def test_security_password(self):
        password = self.instance.prepare_password()
        path = self.instance.get_data_path(WEB_PASSWORD_FILE_NAME)

        with open(path, encoding="utf-8") as passwordFile:
            assert password not in passwordFile.read()

        if os.name != "nt":
            assert os.stat(path).st_mode & 0o777 == WEB_FILE_PERMISSIONS

        assert password not in str(self.instance) + self.instance.to_json()

    def test_security_without_password_file(self):
        server = self.instance.create_server()
        assert server.check_visitor("", "", "a") == ""
        server.set_password_record({})
        assert server.check_visitor("", TESTED_PASSWORD, "a") == ""
