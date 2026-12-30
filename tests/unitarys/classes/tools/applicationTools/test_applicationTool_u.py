"""extra import"""
import os
import sys
import unittest
from pathlib import Path
from unittest import mock

"""core imports"""
from classes.tools.applicationTools.applicationTool import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationTool_u(CommonClassTests_u, ApplicationTests, unittest.TestCase):
    """
        testing class of the ApplicationTool

            heritage:
                CommonClassTests_u
                ApplicationTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                check methods
                sheet errors
                application errors
                find methods
                find application process
                application checksum
                application files refused
                application command
                paths
                authorizations path
                sheet methods
                authorization methods
                damaged authorizations
                load application class
                load application class refused
                process records
                stop request
                application log
                application files state
    """

    coreClass = ApplicationTool

    def setUp(self):
        ApplicationTests.setUp(self)
        self.instance = ApplicationTool(id=1, toolId=10, toolConfig={"timeout": 5}, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

        # the classes loaded by the tests are forgotten
        self.addCleanup(setattr, sys, "path", sys.path.copy())

    def test_class_conformity(self):
        assert isinstance(self.instance, Tool)
        assert (self.instance.classType, self.instance.className, self.instance.toolType, self.instance.toolName) == ("ApplicationTool", "ApplicationTool", "applicationTool", "ApplicationTool")
        assert self.instance.isConform == True

    def test_creation(self):
        tool = ApplicationTool()
        assert tool.readOnly == True
        assert (tool.toolVersion, tool.description) == ("1.0.0", "instance of application tool")

        with self.assertRaises(TypeError):
            ApplicationTool(toolName=1)

    def test_check_methods(self):
        for text in ("", "weather", "météo du salon", "a" * 100):
            assert ApplicationTool.check_text_conformity(text) == True, text
        for text in ("a" * 101, "a\nb", " a", "a\u202eb", 1, None):
            assert ApplicationTool.check_text_conformity(text) == False, text
        assert ApplicationTool.check_text_conformity("a" * 101, 200) == True

        for startFile in ("main.py", "code/main.py", "database.py", "code/data/main.py"):
            assert ApplicationTool.check_start_file_conformity(startFile) == True, startFile
        for startFile in ("", "main.txt", "../main.py", "code/../main.py", "/main.py", "code//main.py", "C:/main.py", "C:main.py", "code\\main.py", "data/main.py", "Data/main.py", "data./main.py", "data /main.py", 1, None):
            assert ApplicationTool.check_start_file_conformity(startFile) == False, startFile

        assert ApplicationTool.check_sheet_conformity({"name": "weather"}) == True
        assert ApplicationTool.check_sheet_conformity({}) == False
        assert ApplicationTool.is_application_conform(self.create_folder()) == True
        assert ApplicationTool.is_application_conform(self.directory) == False

    def test_sheet_errors(self):
        for name, badValue in [("name", ""), ("name", "a\nb"), ("version", ""), ("version", 1), ("author", None), ("description", "a" * 1001), ("startFile", "../main.py"), ("startsWithSenna", 1)]:
            errors = ApplicationTool.get_sheet_errors({"name": "weather"} | {name: badValue})
            assert len(errors) == 1, name
            assert errors[0].startswith(name), errors

        assert len(ApplicationTool.get_sheet_errors({"name": 1, "version": 1, "author": 1, "description": 1, "startFile": 1, "startsWithSenna": 1})) == 6
        assert ApplicationTool.get_sheet_errors({"name": "weather", "unknown": 1}) == []
        assert ApplicationTool.get_sheet_errors([]) == ["application.json must contain a json object"]

    def test_application_errors(self):
        path = self.create_folder()
        sheetPath = os.path.join(path, "application.json")
        assert ApplicationTool.get_application_errors(path) == []

        self.write_file(sheetPath, "{bad json")
        assert ApplicationTool.get_application_errors(path) == ["application.json must contain a json object"]

        self.write_file(sheetPath, '{"name": "weather", "startFile": "other.py"}')
        assert ApplicationTool.get_application_errors(path) == ["startFile is not found"]

        self.write_file(sheetPath, " " * (MAX_APPLICATION_SHEET_SIZE + 1))
        assert ApplicationTool.get_application_errors(path) == ["application.json is too big"]

        for badDirectory in (self.directory, "", None, 1):
            assert ApplicationTool.get_application_errors(badDirectory) == ["application.json is not found"]

    def test_find_methods(self):
        weather = self.create_folder("weather")
        clock = self.create_folder("clock")
        refused = self.create_folder("refused", version=1)
        os.mkdir(os.path.join(self.applicationsDirectory, "not an application"))

        assert ApplicationTool.find_applications(self.applicationsDirectory) == [clock, weather]
        assert ApplicationTool.find_refused_applications(self.applicationsDirectory) == [refused]

        for badDirectory in (os.path.join(self.directory, "unknown"), "", None):
            assert ApplicationTool.find_applications(badDirectory) == []
            assert ApplicationTool.find_refused_applications(badDirectory) == []

    def test_find_application_process(self):
        path = self.create_folder()
        assert ApplicationTool.find_application_process(path) == UNKNOWN_PROCESS_PID
        assert ApplicationTool.write_running_file(path) == True

        # the program of the tests exists, but it is not the application
        assert ApplicationTool.find_application_process(path) == UNKNOWN_PROCESS_PID

        with mock.patch.object(ProcessTool, "get_process_command", return_value=ApplicationTool.get_application_command(path)):
            assert ApplicationTool.find_application_process(path) == os.getpid()
            assert ApplicationTool.find_application_process(self.create_folder("clock")) == UNKNOWN_PROCESS_PID

    def test_application_checksum(self):
        path = self.create_folder()
        checksum = ApplicationTool.get_application_checksum(path)
        assert len(checksum) == 64
        assert ApplicationTool.get_application_checksum(path) == checksum

        # the same content in another folder has the same checksum
        samePath = self.create_folder("same")
        self.write_file(os.path.join(samePath, "application.json"), Path(path, "application.json").read_text(encoding="utf-8"))
        assert ApplicationTool.get_application_checksum(samePath) == checksum

        # the data can change
        os.mkdir(os.path.join(path, "data"))
        self.write_file(os.path.join(path, "data", "save.txt"), "save")
        assert ApplicationTool.get_application_checksum(path) == checksum

        checksums = {checksum}
        os.mkdir(os.path.join(path, "code"))
        for name, content in [("code/tool.py", ""), ("code/tool.py", "a"), ("tool.py", "a"), ("main.py", "changed")]:
            self.write_file(os.path.join(path, name), content)
            checksums.add(ApplicationTool.get_application_checksum(path))
        os.rename(os.path.join(path, "tool.py"), os.path.join(path, "renamed.py"))
        checksums.add(ApplicationTool.get_application_checksum(path))
        assert len(checksums) == 6

        for badDirectory in (os.path.join(self.directory, "unknown"), "", None):
            assert ApplicationTool.get_application_checksum(badDirectory) == ""

    def test_application_files_refused(self):
        path = self.create_folder()
        os.mkdir(os.path.join(path, "code"))

        with mock.patch.object(FileTool, "get_file_checksum", return_value=""):
            assert ApplicationTool.get_application_checksum(path) == ""
        with mock.patch.object(FileTool, "is_file_symlink", return_value=True):
            assert ApplicationTool.get_application_checksum(path) == ""
        with mock.patch.object(FolderTool, "is_folder_link", return_value=True):
            assert ApplicationTool.get_application_checksum(path) == ""
        for content in (False, {"files": [], "subfolders": [], "isComplete": False}):
            with mock.patch.object(FolderTool, "explore_folder", return_value=content):
                assert ApplicationTool.get_application_checksum(path) == ""

    def test_application_command(self):
        path = self.create_folder()
        assert ApplicationTool.get_application_command(path) == [sys.executable, ApplicationTool.get_launcher_path(), path, ApplicationTool.get_application_checksum(path)]
        assert ApplicationTool.get_application_command(self.directory) == []

        with mock.patch.object(ApplicationTool, "get_application_checksum", return_value=""):
            assert ApplicationTool.get_application_command(path) == []

    def test_paths(self):
        assert os.path.isfile(ApplicationTool.get_launcher_path()) == True
        assert ApplicationTool.get_application_file_path("weather", "save.txt") == os.path.join("weather", "data", "save.txt")

        for values in (("", "a"), (" ", "a"), (None, "a"), ("a", None)):
            assert ApplicationTool.get_application_file_path(*values) == ""

    def test_authorizations_path(self):
        assert ApplicationTool.get_authorizations_path() == os.path.join(self.directory, "user", "authorizations.json")
        assert ApplicationTool.set_authorizations_path(1) == False
        assert ApplicationTool.set_authorizations_path("") == True
        assert ApplicationTool.get_authorizations_path() == os.path.join(os.path.expanduser("~"), ".senna", "applicationAuthorizations.json")

    def test_sheet_methods(self):
        path = self.create_folder(author="tetrew", unknown="kept")
        sheet = {"name": "weather", "version": "1.0.0", "author": "tetrew", "description": "", "startFile": "main.py", "startsWithSenna": False}
        assert ApplicationTool.read_application_sheet(path) == sheet
        assert ApplicationTool.read_application_sheet(self.directory) == {}

        assert ApplicationTool.write_application_sheet(path, sheet | {"version": "2.0.0"}) == True
        assert ApplicationTool.read_application_sheet(path) == sheet | {"version": "2.0.0"}
        assert JsonFileTool.read_json_file(os.path.join(path, "application.json"))["unknown"] == "kept"

        # new application
        newPath = os.path.join(self.applicationsDirectory, "new")
        os.mkdir(newPath)
        assert ApplicationTool.write_application_sheet(newPath, {"name": "new"}) == True
        assert JsonFileTool.read_json_file(os.path.join(newPath, "application.json")) == sheet | {"name": "new", "author": ""}

        for values in ((path, {"name": ""}), (path, None), ("", sheet), (None, sheet), (os.path.join(self.directory, "unknown"), sheet)):
            assert ApplicationTool.write_application_sheet(*values) == False

        # sheet changed between the check and the reading
        with mock.patch.object(JsonFileTool, "read_json_file", side_effect=[{"name": "weather"}, False]):
            assert ApplicationTool.read_application_sheet(path) == {}

    def test_authorization_methods(self):
        path = self.create_folder()
        checksum = ApplicationTool.get_application_checksum(path)
        assert ApplicationTool.is_application_authorized(path) == False
        assert ApplicationTool.get_authorized_checksum(path) == ""
        assert ApplicationTool.revoke_application_authorization(path) == False

        for badChecksum in ("", "bad", None, 1):
            assert ApplicationTool.authorize_application(path, badChecksum) == False
        assert ApplicationTool.authorize_application(self.directory, ApplicationTool.get_application_checksum(self.directory)) == False
        assert ApplicationTool.read_authorizations() == {}

        assert ApplicationTool.authorize_application(path, checksum) == True
        assert ApplicationTool.is_application_authorized(path) == True
        assert ApplicationTool.get_authorized_checksum(path) == checksum
        assert ApplicationTool.read_authorizations() == {os.path.normcase(path): checksum}

        # another application is not authorized
        assert ApplicationTool.is_application_authorized(self.create_folder("clock")) == False

        assert ApplicationTool.revoke_application_authorization(path) == True
        assert ApplicationTool.is_application_authorized(path) == False

        # the permissions of the folder can not be changed: the file is still written
        ApplicationTool.set_authorizations_path(os.path.join(self.directory, "usbKey", "authorizations.json"))
        with mock.patch("os.chmod", side_effect=OSError("refused")):
            assert ApplicationTool.write_authorizations({path: checksum}) == True

    def test_damaged_authorizations(self):
        path = self.create_folder()
        os.mkdir(os.path.join(self.directory, "user"))

        for content in ("{bad", "[]", '{"%s": 1}' % path.replace("\\", "/")):
            self.write_file(ApplicationTool.get_authorizations_path(), content)
            assert ApplicationTool.read_authorizations() == {}
            assert ApplicationTool.is_application_authorized(path) == False

    def test_load_application_class(self):
        applicationClass = ApplicationTool.load_application_class(self.create_folder(), Application)
        assert applicationClass.__name__ == "TestedApplication"
        assert issubclass(applicationClass, Application)

        # the application imports its other file, and the daughter is taken
        code = "from testedHelper import HELP\nfrom classes.applications.application import Application\nclass First(Application):\n    pass\nclass Second(First):\n    help = HELP\n"
        path = self.create_folder("clock", code)
        self.write_file(os.path.join(path, "testedHelper.py"), "HELP = 'help'")
        applicationClass = ApplicationTool.load_application_class(path, Application)
        assert (applicationClass.__name__, applicationClass.help) == ("Second", "help")
        assert ApplicationTool.load_application_class(path, Application).__name__ == "Second"

    def test_load_application_class_refused(self):
        code = "from classes.applications.application import Application\n"

        for number, (badCode, text) in enumerate([(code, "0 found"), (code + "class A(Application):\n    pass\nclass B(Application):\n    pass\n", "2 found"), ("bad code", "SyntaxError"), ("import unknownModule", "ModuleNotFoundError")]):
            path = self.create_folder(f"bad{number}", badCode)
            assert ApplicationTool.load_application_class(path, Application) is None
            assert text in Path(path, "data", "application.log").read_text(encoding="utf-8")

        assert ApplicationTool.load_application_class(self.directory, Application) is None

    def test_process_records(self):
        path = self.create_folder()
        identity = ProcessTool.get_process_identity(os.getpid())
        assert ApplicationTool.is_running_file_present(path, identity) == False
        assert ApplicationTool.write_running_file(path) == True
        assert ApplicationTool.is_running_file_present(path, identity) == True
        assert ApplicationTool.is_running_file_present(path, "other") == False
        assert ApplicationTool.remove_running_file(path) == True
        assert ApplicationTool.remove_running_file(path) == False

        assert ApplicationTool.write_process_record(path, "test.json", 1, "") == False
        assert ApplicationTool.write_process_record("", "test.json", 1, "identity") == False
        assert ApplicationTool.write_process_record(os.path.join(self.directory, "unknown"), "test.json", 1, "identity") == False

        for content in ("{bad", "[]", "{}", '{"pid": -1, "identity": "a"}', '{"pid": 1}', '{"pid": 1, "identity": ""}', '{"pid": true, "identity": "a"}'):
            self.write_file(os.path.join(path, "data", "test.json"), content)
            assert ApplicationTool.read_process_record(path, "test.json") == {}, content

    def test_stop_request(self):
        path = self.create_folder()
        pid = os.getpid()
        parentPid = ProcessTool.get_process_parent(pid)
        assert ApplicationTool.is_application_stop_asked(path) == False

        # the parent: python of a virtual environment of Windows
        for askedPid in (pid, parentPid):
            assert ApplicationTool.ask_application_to_stop(path, askedPid, ProcessTool.get_process_identity(askedPid)) == True
            assert ApplicationTool.is_application_stop_asked(path) == True

        # request for an older program
        assert ApplicationTool.ask_application_to_stop(path, pid, "old identity") == True
        assert ApplicationTool.is_application_stop_asked(path) == False

        assert ApplicationTool.remove_stop_file(path) == True
        assert ApplicationTool.remove_stop_file(path) == False

    def test_application_log(self):
        path = self.create_folder()
        assert ApplicationTool.write_application_log(path, "first message") == True
        assert ApplicationTool.write_application_log(path, "second message", "ERROR") == True
        assert "first message" in Path(path, "data", "application.log").read_text(encoding="utf-8")

        with mock.patch.object(LogFileTool, "is_log_rotation_needed", return_value=True):
            assert ApplicationTool.write_application_log(path, "third message") == True
        assert "first message" not in Path(path, "data", "application.log").read_text(encoding="utf-8")

        for values in (("", "a"), (os.path.join(self.directory, "unknown"), "a"), (path, "a", "BAD LEVEL")):
            assert ApplicationTool.write_application_log(*values) == False

    def test_application_files_state(self):
        path = self.create_folder()
        filePath = os.path.join(path, BASIC_APPLICATION_START_FILE)
        states = [ApplicationTool.get_application_files_state(path)]
        assert ApplicationTool.get_application_files_state(path) == states[0]

        # content with another size, new file, date changed, file removed
        self.write_file(filePath, "# changed")
        states.append(ApplicationTool.get_application_files_state(path))
        self.write_file(os.path.join(path, "other.py"), "")
        states.append(ApplicationTool.get_application_files_state(path))
        os.utime(filePath, (1, 1))
        states.append(ApplicationTool.get_application_files_state(path))
        os.remove(filePath)
        states.append(ApplicationTool.get_application_files_state(path))
        assert "" not in states
        assert len(set(states)) == len(states)

        # the data folder can change
        os.mkdir(os.path.join(path, "data"))
        self.write_file(os.path.join(path, "data", "values.txt"), "")
        assert ApplicationTool.get_application_files_state(path) == states[-1]

        for badPath in ("", None, os.path.join(self.directory, "unknown")):
            assert ApplicationTool.get_application_files_state(badPath) == ""
        with mock.patch.object(ApplicationTool, "get_application_files", return_value=[os.path.join(path, "removed.py")]):
            assert ApplicationTool.get_application_files_state(path) == ""
