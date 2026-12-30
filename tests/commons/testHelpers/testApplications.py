"""
    applications used by the tests: each test has its own folder of applications and its own file of authorizations

        WAITING_CODE: application which waits for the request to stop, on_stop writes a file
        FAILING_CODE: application which crashes immediately

    ApplicationTests: class mother of the tests which start real applications
"""

"""extra import"""
import json
import os
import tempfile
import time

"""core imports"""
from globalValues import *
from classes.applications.application import Application
from classes.tools.applicationTools.applicationTool import ApplicationTool
from classes.tools.processTools.processTool import ProcessTool

WAITING_CODE = """
from classes.applications.application import Application

class TestedApplication(Application):
    def on_start(self):
        while self.wait_stop(5) == False:
            self.write_log("work")

    def on_stop(self):
        with open(self.get_data_path("stopped.txt"), "w") as stoppedFile:
            stoppedFile.write("on_stop is executed")
"""

FAILING_CODE = """
from classes.applications.application import Application

class TestedApplication(Application):
    def on_start(self):
        raise RuntimeError("test crash")
"""

class ApplicationTests:
    """
        class mother of the tests of the applications
    """

    def setUp(self):
        # realpath: on macOS and Windows, the path of the temporary folder can be a link or a short name
        temporaryFolder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(temporaryFolder.cleanup)
        self.directory = os.path.realpath(temporaryFolder.name)
        self.applicationsDirectory = os.path.join(self.directory, "applications")
        os.mkdir(self.applicationsDirectory)

        # the authorizations of the user of the computer are never modified by the tests
        self.addCleanup(ApplicationTool.set_authorizations_path, ApplicationTool.authorizationsPath)
        ApplicationTool.set_authorizations_path(os.path.join(self.directory, "user", "authorizations.json"))

    def create_folder(self, name: str = "weather", code: str = WAITING_CODE, **sheet):
        """
            method used for create the folder of an application

                return:
                    str (path of the folder)
        """
        path = os.path.join(self.applicationsDirectory, name)
        os.mkdir(path)
        self.write_file(os.path.join(path, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": name} | sheet))
        self.write_file(os.path.join(path, BASIC_APPLICATION_START_FILE), code)

        return path

    def write_file(self, path: str, content: str):
        """
            method used for write a file
        """
        with open(path, "w", encoding="utf-8") as writtenFile:
            writtenFile.write(content)

    def create_application(self, name: str = "weather", code: str = WAITING_CODE, isAuthorized: bool = True, **sheet):
        """
            method used for create an application, its program is stopped at the end of the test

                return:
                    Application
        """
        application = Application.__init_from_directory__(self.create_folder(name, code, **sheet), readOnly=False)
        self.addCleanup(self.kill_application, application)

        if isAuthorized:
            assert application.authorize() == True

        return application

    def kill_application(self, application: Application):
        """
            method used for be sure that the program of an application is ended
        """
        application.unwatch()
        application.refresh()

        if application.applicationState == APPLICATION_RUNNING:
            assert application.applicationProcess.kill() == True

    def is_same_program(self, foundPid: int, startedPid: int):
        """
            method used for know if a program found again is the one started before
            (in a virtual environment of Windows, the python started by senna starts itself the real python: the application gives the number of the child)

                return:
                    bool
        """
        return startedPid in (foundPid, ProcessTool.get_process_parent(foundPid))

    def read_log(self, application: Application):
        """
            method used for read the log of an application

                return:
                    str ("" if there is no log)
        """
        content = ""
        path = application.get_data_path(APPLICATION_LOG_FILE_NAME)

        if os.path.exists(path):
            with open(path, encoding="utf-8") as logFile:
                content = logFile.read()

        return content

    def wait_until(self, condition, timeout: float = 30):
        """
            method used for wait until a condition is true

                return:
                    bool (False if the condition is still false after the timeout)
        """
        startTime = time.monotonic()

        while condition() == False and time.monotonic() - startTime < timeout:
            time.sleep(0.05)

        return condition()

    def wait_log(self, application: Application, text: str):
        """
            method used for wait until the application writes a text in its log
        """
        assert self.wait_until(lambda: text in self.read_log(application)) == True, self.read_log(application)
