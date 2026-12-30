"""extra import"""
import json
import os
import threading
import unittest

"""core imports"""
from classes.tools.applicationTools.applicationTool import *
from tests.commons.testHelpers.testApplications import *

class Test_applicationTool_s(ApplicationTests, unittest.TestCase):
    """
        security testing class of the ApplicationTool

            heritage:
                ApplicationTests

            test scenarios:
                1. A locked tool does not change
                2. The search of the applications never executes their code
                3. An application can not contain its own authorization
                4. A link to a file outside of the application is refused
                5. A file added near the code removes the authorization
                6. A false file of the program in progress never names another program
                7. The errors of a sheet never contain its values
                8. Several threads authorize applications at the same time: no authorization is lost
    """

    def test_security_readonly_bypass_attempts(self):
        lockedTool = ApplicationTool(toolConfig={"safeMode": True})
        checksum = lockedTool.checksum

        for name, value in [("toolName", "forged"), ("toolConfig", {}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(lockedTool, name, value)

        assert lockedTool.update({"toolName": "forged"}) == False
        assert lockedTool.from_dict(ApplicationTool(readOnly=False).to_dict()) == False
        assert lockedTool.checksum == checksum

    def test_security_code_never_executed_by_the_search(self):
        proof = os.path.join(self.directory, "executed.txt")
        path = self.create_folder(code=f"open({proof!r}, 'w').close()")

        assert ApplicationTool.find_applications(self.applicationsDirectory) == [path]
        assert ApplicationTool.read_application_sheet(path) != {}
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True
        assert ApplicationTool.get_application_command(path) != []
        assert os.path.exists(proof) == False

    def test_security_authorization_inside_the_application(self):
        path = self.create_folder(isAuthorized=True, authorized=True)
        os.mkdir(os.path.join(path, "data"))
        content = json.dumps({path: ApplicationTool.get_application_checksum(path)})

        for directory in (os.path.join(path, "data"), self.applicationsDirectory):
            self.write_file(os.path.join(directory, APPLICATION_AUTHORIZATIONS_FILE_NAME), content)
        assert ApplicationTool.is_application_authorized(path) == False

    def test_security_links(self):
        outside = os.path.join(self.directory, "outside")
        os.mkdir(outside)
        self.write_file(os.path.join(outside, "tool.py"), "")
        path = self.create_folder()

        for target, name in [(os.path.join(outside, "tool.py"), "tool.py"), (outside, "tools")]:
            link = os.path.join(path, name)

            try:
                os.symlink(target, link, target_is_directory=os.path.isdir(target))
            except OSError:
                self.skipTest("Windows refuses the links without the developer mode")

            assert ApplicationTool.get_application_checksum(path) == ""
            assert ApplicationTool.get_application_command(path) == []
            os.unlink(link)

        assert ApplicationTool.get_application_checksum(path) != ""

    def test_security_added_file(self):
        path = self.create_folder()
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True

        # python would read this file in place of its own json
        os.mkdir(os.path.join(path, "__pycache__"))
        for name in ("json.py", os.path.join("__pycache__", "tool.pyc")):
            self.write_file(os.path.join(path, name), "")
            assert ApplicationTool.is_application_authorized(path) == False
            os.unlink(os.path.join(path, name))
            assert ApplicationTool.is_application_authorized(path) == True

    def test_security_false_running_file(self):
        path = self.create_folder()
        os.mkdir(os.path.join(path, "data"))

        # the program of the tests and its parent are not the application
        for pid in (os.getpid(), ProcessTool.get_process_parent(os.getpid())):
            self.write_file(os.path.join(path, "data", APPLICATION_RUNNING_FILE_NAME), json.dumps({"pid": pid, "identity": ProcessTool.get_process_identity(pid)}))
            assert ApplicationTool.find_application_process(path) == UNKNOWN_PROCESS_PID

    def test_security_values_never_in_the_errors(self):
        sheet = {name: "valeur-secrete\n" for name in ("name", "version", "author", "description", "startFile", "startsWithSenna")}
        errors = ApplicationTool.get_sheet_errors(sheet)
        assert len(errors) == 6
        assert "valeur-secrete" not in str(errors)

    def test_security_authorizations_of_several_threads(self):
        paths = [self.create_folder(f"application{number}") for number in range(8)]
        readyThreads = threading.Barrier(len(paths))
        results = []

        def authorize_several_times(path: str):
            checksum = ApplicationTool.get_application_checksum(path)
            readyThreads.wait(30)

            for number in range(5):
                results.append(ApplicationTool.authorize_application(path, checksum))

                # the authorization is never lost, even during the changes of the others
                results.append(ApplicationTool.is_application_authorized(path))

        threads = [threading.Thread(target=authorize_several_times, args=(path,), daemon=True) for path in paths]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert results == [True] * 80
        assert len(ApplicationTool.read_authorizations()) == len(paths)
