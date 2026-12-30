"""extra import"""
import os
import threading
import unittest

"""core imports"""
from classes.monitors.applicationMonitor import *
from tests.commons.testHelpers.testApplications import *

# application which would leave a trace if its code was executed
TRACE_CODE = """
import os
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "trace.txt"), "w").close()
"""

class Test_applicationMonitor_s(ApplicationTests, unittest.TestCase):
    """
        security testing class of the ApplicationMonitor

            heritage:
                ApplicationTests

            test scenarios:
                1. The code of an application which is not authorized is never executed
                2. Files changed with their old date are never started
                3. An application can not take the name, and the authorization, of another one
                4. The folder and the description of an application are never in the log or the events
                5. Applications started and stopped by several threads during the checks
    """

    def setUp(self):
        ApplicationTests.setUp(self)
        self.events = []
        self.monitor = ApplicationMonitor(applicationsDirectory=self.applicationsDirectory, monitorInterval=0.01, logFilePath=os.path.join(self.directory, "monitor.log"), readOnly=False)
        self.monitor.on_event = self.events.append
        self.addCleanup(self.kill_applications)

    def kill_applications(self):
        self.monitor.stop()
        for name in self.monitor.get_application_names():
            self.monitor.get_application(name).applicationProcess.kill()

    def authorize_folder(self, path: str):
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True

    def test_security_code_not_authorized(self):
        path = self.create_folder("weather", TRACE_CODE, startsWithSenna=True)
        os.mkdir(os.path.join(path, "data"))

        for number in range(3):
            assert self.monitor.check() == False
        assert self.monitor.start_application("weather") == False
        assert self.monitor.restart_application("weather") == False
        assert self.monitor.authorize_application("weather", "") == False
        assert self.monitor.authorize_application("weather", None) == False
        assert self.monitor.start_process("weather") == False
        assert self.monitor.monitorProcessCount == 0
        assert os.listdir(os.path.join(path, "data")) == []

    def test_security_files_changed_with_their_old_date(self):
        path = self.create_folder("weather")
        codePath = os.path.join(path, BASIC_APPLICATION_START_FILE)
        self.authorize_folder(path)
        assert self.monitor.check() == True

        # same size, same date
        informations = os.stat(codePath)
        self.write_file(codePath, WAITING_CODE.replace("work", "evil"))
        os.utime(codePath, ns=(informations.st_atime_ns, informations.st_mtime_ns))
        assert self.monitor.start_application("weather") == False
        assert isinstance(self.events[-1], ApplicationNotAuthorized) == True

    def test_security_stolen_name(self):
        self.authorize_folder(self.create_folder("weather"))
        assert self.monitor.check() == True
        thief = self.create_folder("athief", startsWithSenna=True)
        self.write_file(os.path.join(thief, APPLICATION_SHEET_FILE_NAME), '{"name": "weather", "startsWithSenna": true}')

        assert self.monitor.check() == True
        assert self.monitor.get_application("weather").applicationDirectory == os.path.join(self.applicationsDirectory, "weather")
        assert self.monitor.monitorProcessCount == 0
        assert isinstance(self.events[-1], FailedRegisterApplication) == True

    def test_security_private_informations(self):
        path = self.create_folder("weather", description="valeur-secrete", startsWithSenna=True)
        self.authorize_folder(path)
        self.monitor.check()
        self.monitor.stop_application("weather", 30, True)
        self.write_file(os.path.join(path, "other.py"), "jeton-secret")
        self.monitor.check()
        self.monitor.start_application("weather")

        assert len(self.events) >= 5
        with open(self.monitor.logFilePath, encoding=BYTES_ENCODING) as logFile:
            exported = [logFile.read(), *[event.to_json() for event in self.events], *[str(event) for event in self.events]]
        for text in exported:
            for secret in ("valeur-secrete", "jeton-secret", self.directory):
                assert secret not in text

    def test_security_several_threads(self):
        names = ["first", "second", "third"]
        errors = []

        for name in names:
            self.authorize_folder(self.create_folder(name))
        assert self.monitor.check() == True

        def use_application(name: str):
            try:
                for number in range(3):
                    assert self.monitor.start_application(name) == True
                    assert self.monitor.get_application(name) is not None
                    assert self.monitor.get_unauthorized_applications() == []
                    assert self.monitor.stop_application(name, 30, True) == True
            except Exception as error:
                errors.append(error)

        assert self.monitor.start() == True
        threads = [threading.Thread(target=use_application, args=(name,)) for name in names]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(60)

        assert errors == []
        assert self.monitor.stop() == True
        assert [event for event in self.events if isinstance(event, (ApplicationCrashed, Error))] == []
