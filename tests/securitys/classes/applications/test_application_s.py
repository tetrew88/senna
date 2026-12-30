"""extra import"""
import os
import subprocess
import unittest

"""core imports"""
from classes.applications.application import *
from classes.events.applicationEvents.applicationOperationEvents.applicationStarted import ApplicationStarted
from classes.monitors.processMonitor import ProcessMonitor
from tests.commons.testHelpers.testApplications import *

class Test_application_s(ApplicationTests, unittest.TestCase):
    """
        security testing class of the Application

            heritage:
                ApplicationTests

            test scenarios:
                1. An application is never started without the authorization of the user
                2. An application changed after its authorization is never started
                3. Files changed between the check of senna and the start of the program: the program refuses to execute them
                4. An application whose authorization is removed is not started again by a monitor
                5. A bad application never disturbs senna
                6. A false request to stop has no effect
                7. The folder and the description are never in an event
                8. A text can not write a false line
                9. The launcher refuses to be used without checksum
    """

    def create_proof(self, name: str = "weather", **values):
        """
            method used for create an application which writes a file if it is executed

                return:
                    tuple (application, path of the file)
        """
        proof = os.path.join(self.directory, "executed.txt")

        return self.create_application(name, f"open({proof!r}, 'w').close()\n" + WAITING_CODE, **values), proof

    def test_security_without_authorization(self):
        application, proof = self.create_proof(isAuthorized=False)
        assert (application.start(), application.restart(), application.watch(ProcessMonitor(readOnly=False))) == (False, False, False)
        assert application.get_state() == "stopped"
        assert os.path.exists(proof) == False

    def test_security_changed_application(self):
        application, proof = self.create_proof()
        self.write_file(os.path.join(application.applicationDirectory, "added.py"), "")
        assert application.is_authorized() == False
        assert application.start() == False
        assert application.authorize() == False
        assert os.path.exists(proof) == False

    def test_security_files_changed_during_the_start(self):
        application, proof = self.create_proof(isAuthorized=False)
        command = ApplicationTool.get_application_command(application.applicationDirectory)
        self.write_file(os.path.join(application.applicationDirectory, "added.py"), "")

        assert subprocess.run(command, cwd=application.applicationDirectory, timeout=60).returncode == APPLICATION_REFUSED_CODE
        assert os.path.exists(proof) == False
        assert "start refused" in self.read_log(application)

    def test_security_removed_authorization(self):
        application = self.create_application()
        monitor = ProcessMonitor(maxProcessRestarts=1, readOnly=False)
        assert application.watch(monitor) == True
        assert monitor.check() == True
        self.wait_log(application, "work")
        assert application.revoke_authorization() == True

        # the application continues, but it is not started again after its end
        assert application.get_state() == "running"
        assert ProcessTool.kill_process(application.applicationProcess.processPid) == True
        for number in range(3):
            monitor.check()
        assert application.get_state() == "crashed"
        assert monitor.get_process_state("weather") == "abandoned"

    def test_security_bad_applications(self):
        for number, code in enumerate(["bad code", "raise SystemExit(5)", "import os\nos._exit(9)", FAILING_CODE]):
            application = self.create_application(f"bad{number}", code)
            assert application.start() == True
            assert self.wait_until(lambda: application.get_state() == "crashed") == True, code
            assert application.start() == True
            assert self.wait_until(lambda: application.get_state() == "crashed") == True, code

    def test_security_false_stop_request(self):
        application = self.create_application()
        assert application.start() == True
        self.wait_log(application, "work")
        process = application.applicationProcess

        assert ApplicationTool.ask_application_to_stop(application.applicationDirectory, process.processPid, "old identity") == True
        self.write_file(application.get_data_path(APPLICATION_RUNNING_FILE_NAME), "{bad")
        assert process.wait(1.5) == False
        assert application.get_state() == "running"
        assert application.stop() == True

    def test_security_informations_never_in_an_event(self):
        application = Application(applicationDirectory=self.directory, applicationName="weather", applicationDescription="valeur-secrete")
        event = ApplicationStarted(readOnly=False)
        assert event.set_target_from_application(application) == True
        for text in (str(event), event.to_dict().__str__()):
            assert os.path.basename(self.directory) not in text
            assert "valeur-secrete" not in text

    def test_security_texts_on_several_lines(self):
        application = Application(readOnly=False)
        for name in ("applicationName", "applicationVersion", "applicationAuthor", "applicationDescription"):
            for text in ("a\nERROR false line", "a\r", "a\u202eb"):
                with self.assertRaises(TypeError):
                    setattr(application, name, text)

        # the log keeps each message on only one line
        application = self.create_application()
        assert application.write_log("message\nERROR false line") == True
        assert len(self.read_log(application).splitlines()) == 1

    def test_security_launcher(self):
        path = self.create_folder()
        for arguments in ([], [path], [path, ""], [path, "bad"]):
            result = subprocess.run([ProcessTool.get_python_path(), ApplicationTool.get_launcher_path(), *arguments], capture_output=True, timeout=60)
            assert result.returncode in (1, APPLICATION_REFUSED_CODE), arguments
        assert os.path.exists(os.path.join(path, "data", "stopped.txt")) == False
