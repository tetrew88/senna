"""extra import"""
import os
import shutil
import signal
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

"""core imports"""
from classes.applications.application import *
from classes.monitors.processMonitor import ProcessMonitor
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testApplications import *

class Test_application_u(CommonClassTests_u, ApplicationTests, unittest.TestCase):
    """
        testing class of the Application

            heritage:
                CommonClassTests_u
                ApplicationTests

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                init from directory
                properties
                readOnly properties
                check methods
                stop methods of the program
                run
                run with errors
                run with exit
                widget
                system requests
                launch
                launch refused
                sheet methods
                authorization methods
                manipulation methods
                monitor methods
                methods of a locked class
                update
                to_dict and from_dict
                refusal of the mother
                __str__
    """

    coreClass = Application

    values = {"applicationName": "weather", "applicationVersion": "2.0.0", "applicationAuthor": "tetrew", "applicationDescription": "show the weather", "applicationStartFile": "code/main.py", "applicationStartsWithSenna": True}

    def setUp(self):
        ApplicationTests.setUp(self)
        self.instance = Application(applicationDirectory=self.directory, **self.values, id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

        # launch and run change these values for their own program
        self.addCleanup(setattr, sys, "path", sys.path.copy())
        self.addCleanup(setattr, ProcessTool, "sennaProgramName", ProcessTool.sennaProgramName)
        for request in (signal.SIGTERM, signal.SIGINT):
            self.addCleanup(signal.signal, request, signal.getsignal(request))

    def test_class_conformity(self):
        assert isinstance(self.instance, MainClass)
        assert (self.instance.classType, self.instance.className) == ("Application", "Application")
        assert self.instance.isConform == True

    def test_creation(self):
        for name, value in self.values.items():
            assert getattr(self.instance, name) == value
        assert self.instance.applicationDirectory == self.directory
        assert isinstance(self.instance.applicationProcess, ApplicationProcess)

        application = Application()
        assert application.readOnly == True
        assert (application.applicationDirectory, application.applicationName, application.applicationVersion, application.applicationAuthor, application.applicationDescription, application.applicationStartFile, application.applicationStartsWithSenna) == ("", "", "1.0.0", "", "", "main.py", False)
        assert (application.applicationChecksum, application.applicationState) == ("", "stopped")

    def test_creation_with_bad_values(self):
        for values in ({"applicationDirectory": 1}, {"applicationName": "a\nb"}, {"applicationVersion": 1}, {"applicationAuthor": None}, {"applicationDescription": "a" * 1001}, {"applicationStartFile": "../main.py"}, {"applicationStartsWithSenna": 1}, {"id": "bad"}):
            with self.assertRaises(TypeError):
                Application(**values)

    def test_init_from_directory(self):
        path = self.create_folder(author="tetrew", startsWithSenna=True)
        application = Application.__init_from_directory__(path)
        assert application.readOnly == True
        assert (application.applicationDirectory, application.applicationName, application.applicationAuthor, application.applicationStartsWithSenna) == (path, "weather", "tetrew", True)
        assert application.applicationChecksum == ApplicationTool.get_application_checksum(path)

        class ModApplication(Application):
            pass
        assert type(ModApplication.__init_from_directory__(path)) is ModApplication

        with self.assertRaises(ValueError):
            Application.__init_from_directory__(self.directory)

    def test_properties(self):
        badValues = {"applicationName": 1, "applicationVersion": "a\nb", "applicationAuthor": None, "applicationDescription": "a" * 1001, "applicationStartFile": "main.txt", "applicationStartsWithSenna": 1}
        newValues = {"applicationName": "clock", "applicationVersion": "3.0.0", "applicationAuthor": "", "applicationDescription": "a" * 1000, "applicationStartFile": "clock.py", "applicationStartsWithSenna": False}

        for name, value in newValues.items():
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == value
            with self.assertRaises(TypeError):
                setattr(self.instance, name, badValues[name])
            assert getattr(self.instance, name) == value
        assert self.instance.instanceVersion == 7

        self.instance.lock()
        for name, value in newValues.items():
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, value)

    def test_readOnly_properties(self):
        for name in ("applicationDirectory", "applicationChecksum", "applicationState", "applicationProcess"):
            with self.assertRaises(PermissionError):
                setattr(self.instance, name, "")

    def test_check_methods(self):
        for name, badValue in [("applicationDirectory", 1), ("applicationName", "a\nb"), ("applicationVersion", 1), ("applicationAuthor", 1), ("applicationDescription", 1), ("applicationStartFile", "main.txt"), ("applicationStartsWithSenna", 1), ("applicationChecksum", 1), ("applicationState", "bad")]:
            application = Application()
            assert getattr(application, f"check_{name}_conformity")() == True
            setattr(application, f"_{name}", badValue)
            assert getattr(application, f"check_{name}_conformity")() == False
            assert application.check_attributes_conformity() == False

        application = Application()
        application._id = "bad"
        assert application.check_attributes_conformity() == False

    def test_stop_methods_of_the_program(self):
        assert self.instance.is_stop_asked() == False
        startTime = time.monotonic()
        assert self.instance.wait_stop(0.2) == False
        assert 0.15 < time.monotonic() - startTime < 5
        assert self.instance.wait_stop(0) == False

        # asked by another thread of the application
        timer = threading.Timer(0.1, self.instance.ask_stop)
        timer.start()
        assert self.instance.wait_stop() == True
        assert self.instance.is_stop_asked() == True

        # asked by senna
        application = Application(applicationDirectory=self.directory)
        assert ApplicationTool.ask_application_to_stop(self.directory, os.getpid(), ProcessTool.get_process_identity(os.getpid())) == True
        assert application.wait_stop() == True

    def test_run(self):
        steps = []

        class TestedApplication(Application):
            def on_start(self):
                steps.append("start")
                steps.append(ApplicationTool.is_running_file_present(self.applicationDirectory, ProcessTool.get_process_identity(os.getpid())))
                self.ask_stop()

            def on_stop(self):
                steps.append("stop")

        application = TestedApplication(applicationDirectory=self.create_folder(), applicationName="weather", readOnly=False)
        assert application.run() == 0
        assert steps == ["start", True, "stop"]
        assert ProcessTool.get_senna_program_name() == "weather"
        assert "application started" in self.read_log(application)
        assert "application stopped" in self.read_log(application)
        assert os.path.exists(application.get_data_path(APPLICATION_RUNNING_FILE_NAME)) == False

        # the methods to write are empty in the mother
        application = Application(applicationDirectory=self.create_folder("clock"))
        application.ask_stop()
        assert application.run() == 0

    def test_run_with_errors(self):
        application = Application(applicationDirectory=self.create_folder())

        with mock.patch.object(application, "on_start", side_effect=RuntimeError("start crash")), mock.patch.object(application, "on_stop", side_effect=RuntimeError("stop crash")) as onStop:
            assert application.run() == 1
            assert onStop.call_count == 1
        for text in ("start crash", "stop crash"):
            assert text in self.read_log(application)
        assert os.path.exists(application.get_data_path(APPLICATION_RUNNING_FILE_NAME)) == True

        # stop asked: an error at the end is not a crash
        application.ask_stop()
        with mock.patch.object(application, "on_stop", side_effect=RuntimeError("stop crash")):
            assert application.run() == 0

    def test_run_with_exit(self):
        for code, exitCode in [(None, 0), (0, 0), (3, 1), ("bad", 1)]:
            application = Application(applicationDirectory=self.directory)
            with mock.patch.object(application, "on_start", side_effect=SystemExit(code)):
                assert application.run() == exitCode, code

    def test_widget(self):
        application = Application(applicationDirectory=self.create_folder("widget"), readOnly=False)
        os.mkdir(os.path.join(application.applicationDirectory, "data"))
        assert application.create_widget() is None
        assert application.start_widget() == False
        assert application.stop_widget() is None

        from classes.graphics.elements.containers.graphicContainer import GraphicContainer
        from classes.tools.qtTools.qtTool import QtTool
        self.addCleanup(QtTool.set_error_method, None)

        with mock.patch.object(application, "create_widget", return_value=GraphicContainer(elementName="widget")):
            assert application.start_widget() == True
            application.stop_widget()

        with mock.patch.object(application, "create_widget", return_value="widget"):
            assert application.start_widget() == False

        assert "create_widget must give a graphic container" in self.read_log(application)

        element = mock.Mock()
        application.receive_widget_change(element, 5)
        element.receive_change.assert_called_with(5)

    def test_system_requests(self):
        application = Application()
        assert application.listen_system_requests() == True
        signal.raise_signal(signal.SIGTERM)
        assert application.wait_stop() == True

        # only the main thread can receive the requests
        results = []
        work = threading.Thread(target=lambda: results.append(application.listen_system_requests()))
        work.start()
        work.join()
        assert results == [False]

    def test_launch(self):
        code = "from classes.applications.application import Application\nclass Short(Application):\n    def on_start(self):\n        self.write_log('short work')\n        self.ask_stop()\n"
        path = self.create_folder(code=code)
        assert Application.launch(path, ApplicationTool.get_application_checksum(path)) == 0
        assert "short work" in self.read_log(Application(applicationDirectory=path))

        # bad file, then bad __init__
        for name, badCode in [("bad", "bad code"), ("badInit", "from classes.applications.application import Application\nclass Bad(Application):\n    def __init__(self):\n        pass\n")]:
            path = self.create_folder(name, badCode)
            assert Application.launch(path, ApplicationTool.get_application_checksum(path)) == 1
            assert "Traceback" in self.read_log(Application(applicationDirectory=path))

    def test_launch_refused(self):
        path = self.create_folder()

        for checksum in ("", "bad", None):
            assert Application.launch(path, checksum) == 2
        assert Application.launch(os.path.join(self.directory, "unknown"), "") == 2
        assert "not the authorized ones" in self.read_log(Application(applicationDirectory=path))

        with mock.patch.object(ApplicationTool, "find_application_process", return_value=4242):
            assert Application.launch(path, ApplicationTool.get_application_checksum(path)) == 2
        assert "already in progress" in self.read_log(Application(applicationDirectory=path))

    def test_sheet_methods(self):
        application = self.create_application()
        checksum = application.applicationChecksum
        application.applicationVersion = "2.0.0"
        assert application.save_sheet() == True
        assert application.applicationChecksum != checksum
        assert application.is_authorized() == False
        assert ApplicationTool.read_application_sheet(application.applicationDirectory) == application.get_sheet()

        assert ApplicationTool.write_application_sheet(application.applicationDirectory, {"name": "changed"}) == True
        assert application.reload() == True
        assert (application.applicationName, application.applicationVersion) == ("changed", "1.0.0")
        assert application.applicationChecksum == ApplicationTool.get_application_checksum(application.applicationDirectory)

        application.applicationName = ""
        assert application.save_sheet() == False
        os.unlink(os.path.join(application.applicationDirectory, "main.py"))
        assert application.reload() == False

    def test_authorization_methods(self):
        application = self.create_application(isAuthorized=False)
        assert application.is_authorized() == False
        assert application.authorize() == True
        assert application.is_authorized() == True
        assert application.revoke_authorization() == True
        assert application.is_authorized() == False
        assert application.revoke_authorization() == False

        # the content changed since the creation of the class
        self.write_file(os.path.join(application.applicationDirectory, "main.py"), "changed")
        assert application.authorize() == False
        assert application.reload() == True
        assert application.authorize() == True

    def test_manipulation_methods(self):
        application = self.create_application(isAuthorized=False)
        assert application.get_state() == "stopped"
        assert (application.start(), application.restart(), application.stop()) == (False, False, False)

        assert application.authorize() == True
        assert application.start() == True
        assert application.applicationState == "running"
        assert application.start() == False
        self.wait_log(application, "work")

        assert application.restart() == True
        assert application.get_state() == "running"
        assert application.stop(forceStop=True) == True
        assert application.applicationState == "stopped"

    def test_monitor_methods(self):
        application = self.create_application(isAuthorized=False)
        monitor = ProcessMonitor(readOnly=False)
        assert application.is_watched() == False
        assert application.unwatch() == False
        assert application.watch(monitor) == False
        assert application.authorize() == True
        assert application.watch("bad") == False
        assert application.watch(ProcessMonitor()) == False

        assert application.watch(monitor) == True
        assert application.is_watched() == True
        assert application.watch(monitor) == False
        assert monitor.get_process("weather") is application.applicationProcess

        assert application.start() == True
        assert monitor.get_process_state("weather") == "running"
        self.wait_log(application, "work")
        assert application.restart() == True
        assert application.stop(forceStop=True) == True
        assert monitor.get_process_state("weather") == "stopped"

        monitor.lock()
        assert application.unwatch() == False
        monitor._readOnly = False
        assert application.unwatch() == True
        assert application.is_watched() == False

        # removed directly from the monitor
        assert application.watch(monitor) == True
        assert monitor.remove_process("weather") == True
        assert application.is_watched() == False

    def test_methods_of_a_locked_class(self):
        self.instance.lock()
        data = self.instance.to_dict()
        for name in ("save_sheet", "reload", "authorize", "revoke_authorization", "refresh", "start", "stop", "restart", "unwatch"):
            assert getattr(self.instance, name)() == False, name
        assert self.instance.watch(ProcessMonitor(readOnly=False)) == False
        assert self.instance.get_state() == "stopped"
        assert self.instance.to_dict() == data

    def test_update(self):
        values = {"applicationName": "clock", "applicationVersion": "3.0.0", "applicationAuthor": "", "applicationDescription": "", "applicationStartFile": "clock.py", "applicationStartsWithSenna": False, "description": "updated"}
        assert self.instance.update(values | {"unknown": 1}) == True
        for name, value in values.items():
            assert getattr(self.instance, name) == value, name

        assert self.instance.update({"unknown": 1}) == False
        assert self.instance.update("bad") == False
        with self.assertRaises(TypeError):
            self.instance.update({"applicationName": 1})

        self.instance.lock()
        assert self.instance.update({"applicationName": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        self.instance._applicationState = "crashed"
        data = self.instance.to_dict()
        for name, value in self.values.items():
            assert data[name] == value
        assert (data["applicationDirectory"], data["applicationState"]) == (self.directory, "crashed")

        application = Application(readOnly=False)
        assert application.from_dict(data) == True
        assert application == self.instance
        assert application.applicationProcess.processDirectory == self.directory

        for badData in (data | {"applicationState": "bad", "applicationName": "refused"}, data | {"applicationChecksum": 1}, {"applicationName": "refused"}, "bad"):
            assert application.from_dict(badData) == False
            assert application.applicationName == "weather"

        self.instance.lock()
        assert self.instance.from_dict(data) == False
        application._applicationName = 1
        assert application.to_dict() == {}

    def test_refusal_of_the_mother(self):
        data = self.instance.to_dict()

        with mock.patch.object(MainClass, "from_dict", return_value=False):
            assert self.instance.from_dict(data) == False
        with mock.patch.object(MainClass, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}

    def test__str__(self):
        text = str(self.instance)
        for name, value in self.values.items():
            assert f"{name}: {value}" in text
        assert "applicationState: stopped" in text

        self.instance._applicationName = 1
        assert str(self.instance) == NOT_CONFORM_TEXT

    def test_notes_and_timers(self):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory, ignore_errors=True)

        with mock.patch("os.path.expanduser", return_value=directory):
            noteManager = self.instance.get_note_manager()
            backupManager = self.instance.get_backup_manager()
            assert self.instance.get_backup_manager() is backupManager
            childModeManager = self.instance.get_child_mode_manager()
            assert self.instance.get_child_mode_manager() is childModeManager
            timerManager = self.instance.get_timer_manager()
            assert (self.instance.get_note_manager() is noteManager, self.instance.get_timer_manager() is timerManager) == (True, True)

        assert backupManager.save_backup({"a": 1}) == childModeManager.set_child_mode("lea", {"childModeDailyTime": 60}) == True
        assert (noteManager.write_note("bread"), timerManager.launch_timer("pasta", 600).timerName) == (True, "pasta")
        assert sorted(os.listdir(os.path.join(directory, ".senna"))) == ["backups", "childModes", "notes", "timers"]

    def test_send_notification(self):
        directory = os.path.join(self.directory, "home user")

        with mock.patch.object(os.path, "expanduser", return_value=directory):
            assert self.instance.send_notification("finished", "the film is ready", "good", 3600) == True
            manager = self.instance.get_notification_manager()
            assert self.instance.get_notification_manager() is manager

        notification = manager.get_notifications()[0]
        assert (notification.notificationTitle, notification.notificationText, notification.notificationLevel, notification.timeToLive, notification.notificationSender) == ("finished", "the film is ready", "good", 3600, self.instance.applicationName)
        assert os.path.isdir(os.path.join(directory, ".senna", "notifications"))

        # a name too long is not written, the message is sent
        self.instance._applicationName = "x" * 101
        assert self.instance.send_notification("other") == True
        assert manager.get_notifications()[0].notificationSender == ""
        assert self.instance.send_notification("other", level="bad") == False
