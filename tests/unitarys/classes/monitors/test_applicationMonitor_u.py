"""extra import"""
import os
import shutil
import unittest
from unittest import mock

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorOperationErrors.failedCheckApplications import FailedCheckApplications
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStarted import ApplicationMonitorStarted
from classes.events.monitorEvents.processMonitorEvents.applicationMonitorEvents.applicationMonitorOperationEvents.applicationMonitorStopped import ApplicationMonitorStopped
from classes.monitors.applicationMonitor import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testApplications import *
from tests.commons.testHelpers.testPrograms import *

class Test_applicationMonitor_u(ApplicationTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitor

            heritage:
                ApplicationTests
                CommonClassTests_u

            attributes:
                monitor: class to test, the checks are done by the tests: it is not started in the background
                events: events received by on_event

            test list (in addition to the inherited tests):
                class conformity
                creation
                creation with bad values
                properties
                check methods
                get methods
                new application
                changed application
                application read while it is written
                unchanged files are not read again
                application known before the start of the monitor
                authorization changed by another program
                removed application
                renamed application
                refused folders
                add_application refusals
                authorize_application
                revoke_application_authorization
                start with senna
                application already in progress
                start_application
                stop_application
                restart_application
                application which can not be watched
                remove_process
                crash and restart
                restart limit and corrected files
                files changed before a restart
                normal end of an application found again
                other program
                error on an application
                application forgotten by on_event
                locked monitor
                start and stop
                event text and log level
                update
                to_dict and from_dict
                __str__
    """

    coreClass = ApplicationMonitor

    def setUp(self):
        ApplicationTests.setUp(self)
        self.monitor = ApplicationMonitor(applicationsDirectory=self.applicationsDirectory, monitorName="testMonitor", monitorInterval=60, id=1, readOnly=False, description="testDescription")
        self.instance = self.monitor
        self.events = []
        self.monitor.on_event = self.events.append
        self.addCleanup(self.kill_applications)

    def kill_applications(self):
        """
            method used for be sure that no program continues after the test
        """
        for name in self.monitor.get_application_names():
            self.monitor.get_application(name).applicationProcess.kill()

    def take_events(self):
        """
            method used for get the new events, then forget them

                return:
                    list of tuple (class of the event, name of the application)
        """
        events = [(type(event), event.targetApplicationName) for event in self.events]
        self.events.clear()

        return events

    def authorize_folder(self, path: str):
        """
            method used for authorize the current files of an application, like another program of senna
        """
        assert ApplicationTool.authorize_application(path, ApplicationTool.get_application_checksum(path)) == True

    def change_code(self, path: str, code: str):
        """
            method used for change the code of an application
        """
        self.write_file(os.path.join(path, BASIC_APPLICATION_START_FILE), code)

    def test_class_conformity(self):
        assert isinstance(self.monitor, ProcessMonitor) == True
        assert issubclass(ApplicationMonitor, Monitor) == True

    def test_creation(self):
        monitor = ApplicationMonitor()
        assert monitor.applicationsDirectory == ""
        assert monitor.maxProcessRestarts == MAX_PROCESS_RESTARTS
        assert monitor.processRestartPeriod == PROCESS_RESTART_PERIOD
        assert monitor.monitorInterval == MONITOR_INTERVAL
        assert monitor.className == "ApplicationMonitor"
        assert monitor.classType == "ApplicationMonitor"
        assert monitor.get_application_names() == []
        assert monitor.check() == True

    def test_creation_with_bad_values(self):
        for values in ({"applicationsDirectory": 1}, {"applicationsDirectory": None}, {"maxProcessRestarts": -1}, {"monitorName": 1}):
            with self.assertRaises(TypeError):
                ApplicationMonitor(**values)

    def test_properties(self):
        self.monitor.applicationsDirectory = "other"
        assert self.monitor.applicationsDirectory == "other"

        with self.assertRaises(TypeError):
            self.monitor.applicationsDirectory = 1

        self.monitor.lock()
        with self.assertRaises(PermissionError):
            self.monitor.applicationsDirectory = "locked"
        assert self.monitor.applicationsDirectory == "other"

    def test_check_methods(self):
        assert self.monitor.check_applicationsDirectory_conformity() == True
        assert self.monitor.check_attributes_conformity() == True
        self.monitor._applicationsDirectory = 1
        assert self.monitor.check_applicationsDirectory_conformity() == False
        assert self.monitor.check_attributes_conformity() == False

    def test_get_methods(self):
        self.create_folder("weather")
        self.authorize_folder(self.create_folder("garden"))
        assert self.monitor.check() == False
        assert self.monitor.get_application_names() == ["garden", "weather"]
        assert self.monitor.get_application("weather").applicationName == "weather"
        assert self.monitor.get_unauthorized_applications() == ["weather"]

        for name in ("unknown", None, []):
            assert self.monitor.get_application(name) is None
            assert self.monitor.check_application(name) == False

    def test_new_application(self):
        path = self.create_folder("weather")
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationDiscovered, "weather")]

        # the same content is signaled only one time, a new content is signaled again
        assert self.monitor.check() == False
        assert self.events == []
        self.change_code(path, FAILING_CODE)
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationDiscovered, "weather")]

        # the new files are read
        assert self.monitor.get_application("weather").applicationChecksum == ApplicationTool.get_application_checksum(path)
        assert self.monitor.monitorProcessCount == 0

    def test_changed_application(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        assert self.monitor.check() == True
        assert self.events == []

        self.write_file(os.path.join(path, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": "weather", "version": "2.0.0"}))
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationFilesChanged, "weather")]
        assert self.monitor.get_application("weather").applicationVersion == "2.0.0"

        # the sheet is damaged: the application is still known, and not authorized
        self.write_file(os.path.join(path, APPLICATION_SHEET_FILE_NAME), "{")
        assert self.monitor.check() == False
        assert self.monitor.get_application("weather").applicationVersion == "2.0.0"
        assert self.take_events() == [(ApplicationFilesChanged, "weather")]

    def test_application_read_while_it_is_written(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        assert self.monitor.check() == True
        contents = ["# complete"]

        def accept(event):
            # the end of the file is written after the check, before the answer of the user
            if isinstance(event, ApplicationFilesChanged):
                checksum = self.monitor.get_application("weather").applicationChecksum

                if contents != []:
                    self.change_code(path, contents.pop())

                self.monitor.authorize_application("weather", checksum)

        self.monitor.on_event = accept
        self.change_code(path, FAILING_CODE)
        assert self.monitor.check() == False
        assert self.monitor.get_unauthorized_applications() == ["weather"]

        # signaled again with its complete content: the user can accept it
        assert self.monitor.check() == True
        assert ApplicationTool.get_authorized_checksum(path) == ApplicationTool.get_application_checksum(path)

    def test_unchanged_files_are_not_read_again(self):
        self.authorize_folder(self.create_folder("weather"))
        assert self.monitor.check() == True

        with mock.patch.object(ApplicationTool, "get_application_checksum", side_effect=AssertionError):
            assert self.monitor.check() == True

    def test_application_known_before_the_monitor(self):
        # authorized during the previous use of senna, then changed while senna was stopped
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.change_code(path, FAILING_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationFilesChanged, "weather")]

    def test_authorization_changed_by_another_program(self):
        path = self.create_folder("weather")
        self.monitor.check()
        self.take_events()

        self.authorize_folder(path)
        assert self.monitor.check() == True
        assert self.take_events() == [(ApplicationAuthorized, "weather")]

        assert ApplicationTool.revoke_application_authorization(path) == True
        assert self.monitor.check() == False
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationAuthorizationRevoked, "weather")]

    def test_removed_application(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()
        shutil.rmtree(path)
        assert self.monitor.check() == True
        assert self.take_events() == [(ApplicationRemoved, "weather")]
        assert self.monitor.get_application_names() == []

    def test_renamed_application(self):
        path = self.create_folder("weather", startsWithSenna=True)
        self.authorize_folder(path)
        assert self.monitor.check() == True
        application = self.monitor.get_application("weather")
        self.take_events()

        self.write_file(os.path.join(path, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": "sky"}))
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationUnregistered, "sky"), (ApplicationFilesChanged, "sky")]
        assert self.monitor.get_application_names() == ["sky"]
        assert self.monitor.get_application("sky") is application

        # it continued: it is only watched again after the authorization
        pid = application.applicationProcess.processPid
        assert self.monitor.authorize_application("sky", application.applicationChecksum) == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("sky") == PROCESS_RUNNING
        assert application.applicationProcess.processPid == pid

    def test_renamed_application_with_a_used_name(self):
        self.create_folder("garden")
        path = self.create_folder("weather")
        self.monitor.check()
        self.take_events()

        self.write_file(os.path.join(path, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": "garden"}))
        for number in range(3):
            assert self.monitor.check() == False
        assert self.take_events() == [(FailedRegisterApplication, "garden")]
        assert self.monitor.get_application_names() == ["garden"]

    def test_refused_folders(self):
        firstPath = self.create_folder("weather")
        secondPath = self.create_folder("weather2")
        self.write_file(os.path.join(secondPath, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": "weather"}))
        damagedPath = self.create_folder("damaged")
        self.write_file(os.path.join(damagedPath, APPLICATION_SHEET_FILE_NAME), "{")

        assert self.monitor.find_applications() == ["weather"]
        assert self.monitor.find_applications() == []
        assert self.take_events() == [(FailedRegisterApplication, "weather")]

        # the sheet is corrected
        self.write_file(os.path.join(damagedPath, APPLICATION_SHEET_FILE_NAME), json.dumps({"name": "corrected"}))
        assert self.monitor.find_applications() == ["corrected"]

        # the name is free again
        shutil.rmtree(firstPath)
        assert self.monitor.find_applications() == ["weather"]
        assert self.monitor.get_application("weather").applicationDirectory == secondPath

    def test_add_application(self):
        application = self.create_application("weather")
        assert self.monitor.add_application(application) == True
        assert self.monitor.add_application(application) == False
        assert self.events == []

        # name already used by an ordinary program
        assert self.monitor.add_process("server", Process(readOnly=False)) == True
        self.events.clear()
        assert self.monitor.add_application(self.create_application("server")) == False
        assert self.take_events() == [(FailedRegisterApplication, "server")]

        for refused in (None, "weather", Application(readOnly=False), Application(applicationName="nowhere", readOnly=False), Application(applicationName="locked", applicationDirectory="folder")):
            assert self.monitor.add_application(refused) == False
        assert self.monitor.get_application_names() == ["weather"]

    def test_authorize_application(self):
        path = self.create_folder("weather")
        self.monitor.check()
        shownChecksum = self.monitor.get_application("weather").applicationChecksum
        self.take_events()

        # the files change after they were shown to the user, and the monitor reads them again
        self.change_code(path, FAILING_CODE)
        self.monitor.check()
        assert self.take_events() == [(ApplicationDiscovered, "weather")]
        assert self.monitor.authorize_application("weather", shownChecksum) == False
        assert self.take_events() == [(FailedAuthorizeApplication, "weather")]

        # the files change just before the authorization: the monitor did not read them
        newChecksum = self.monitor.get_application("weather").applicationChecksum
        self.change_code(path, WAITING_CODE + "# changed")
        assert self.monitor.authorize_application("weather", newChecksum) == False
        self.monitor.check()
        self.take_events()

        assert self.monitor.authorize_application("weather", self.monitor.get_application("weather").applicationChecksum) == True
        assert self.take_events() == [(ApplicationAuthorized, "weather")]
        assert self.monitor.get_unauthorized_applications() == []

        assert self.monitor.authorize_application("unknown", newChecksum) == False
        assert self.take_events() == [(ApplicationNotFound, "")]

    def test_revoke_application_authorization(self):
        self.authorize_folder(self.create_folder("weather"))
        self.monitor.check()
        assert self.monitor.revoke_application_authorization("weather") == True
        assert self.monitor.revoke_application_authorization("weather") == False
        assert self.monitor.revoke_application_authorization("unknown") == False
        assert self.take_events() == [(ApplicationAuthorizationRevoked, "weather"), (ApplicationNotFound, "")]

    def test_set_automatic_start(self):
        assert (self.monitor.set_automatic_start(1), ApplicationMonitor().set_automatic_start(False)) == (False, False)
        assert self.monitor.set_automatic_start(False) == True
        self.authorize_folder(self.create_folder("weather", startsWithSenna=True))
        assert self.monitor.check() == True
        assert self.monitor.get_application("weather").get_state() == APPLICATION_STOPPED
        assert self.monitor.start_application("weather") == True

    def test_start_with_senna(self):
        self.authorize_folder(self.create_folder("weather", startsWithSenna=True))
        self.authorize_folder(self.create_folder("garden"))
        self.create_folder("unauthorized", startsWithSenna=True)
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationDiscovered, "unauthorized"), (ApplicationRegistered, "weather"), (ApplicationStarted, "weather")]
        assert self.monitor.get_process_state("weather") == PROCESS_RUNNING
        assert self.monitor.get_application("weather").get_state() == APPLICATION_RUNNING
        assert self.monitor.get_application("garden").get_state() == APPLICATION_STOPPED

        # started as soon as it is authorized
        assert self.monitor.authorize_application("unauthorized", self.monitor.get_application("unauthorized").applicationChecksum) == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("unauthorized") == PROCESS_RUNNING

        # stopped by the user: not started again
        assert self.monitor.stop_application("weather") == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("weather") == PROCESS_STOPPED

    def test_application_already_in_progress(self):
        application = self.create_application("weather")
        assert application.start() == True
        self.wait_log(application, "work")
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("weather") == PROCESS_RUNNING
        assert self.is_same_program(self.monitor.get_application("weather").applicationProcess.processPid, application.applicationProcess.processPid) == True
        assert self.take_events() == [(ApplicationRegistered, "weather")]

    def test_start_application(self):
        path = self.create_folder("weather")
        self.monitor.check()
        self.take_events()
        assert self.monitor.start_application("weather") == False
        assert self.monitor.start_application("unknown") == False
        assert self.take_events() == [(ApplicationNotAuthorized, "weather"), (ApplicationNotFound, "")]

        # the request is kept until the authorization
        self.authorize_folder(path)
        assert self.monitor.check() == True
        assert self.take_events() == [(ApplicationAuthorized, "weather"), (ApplicationRegistered, "weather"), (ApplicationStarted, "weather")]
        assert self.monitor.start_application("weather") == False

        assert self.monitor.stop_application("weather") == True
        assert self.monitor.start_application("weather") == True
        assert self.take_events() == [(ApplicationStopped, "weather"), (ApplicationStarted, "weather")]

    def test_stop_application(self):
        application = self.create_application("weather")
        assert application.start() == True
        self.wait_log(application, "work")

        # its files changed: the monitor can not watch it, but it can stop it
        self.change_code(application.applicationDirectory, FAILING_CODE)
        assert self.monitor.check() == False
        assert self.monitor.get_process("weather") is None
        self.take_events()
        assert self.monitor.stop_application("weather") == True
        assert self.monitor.stop_application("weather") == False
        assert self.monitor.stop_application("unknown") == False
        assert self.take_events() == [(ApplicationStopped, "weather"), (FailedStopApplication, "weather"), (ApplicationNotFound, "")]

        # it is not started after its authorization
        self.authorize_folder(application.applicationDirectory)
        assert self.monitor.check() == True
        assert self.monitor.monitorProcessCount == 0

    def test_restart_application(self):
        self.authorize_folder(self.create_folder("weather", startsWithSenna=True))
        self.monitor.check()
        application = self.monitor.get_application("weather")
        oldPid = application.applicationProcess.processPid
        self.take_events()
        assert self.monitor.restart_application("weather") == True
        assert application.applicationProcess.processPid != oldPid
        assert self.take_events() == [(ApplicationRestarted, "weather")]

        # new files, not authorized: the application is not stopped
        self.change_code(application.applicationDirectory, FAILING_CODE)
        assert self.monitor.restart_application("weather") == False
        assert self.monitor.restart_application("unknown") == False
        assert application.get_state() == APPLICATION_RUNNING
        assert self.take_events() == [(ApplicationNotAuthorized, "weather"), (ApplicationNotFound, "")]

    def test_application_which_can_not_be_watched(self):
        path = self.create_folder("weather", startsWithSenna=True)
        self.authorize_folder(path)
        self.monitor.find_applications()
        with mock.patch.object(Application, "watch", return_value=False):
            assert self.monitor.check() == True
            assert self.monitor.start_application("weather") == False
        assert self.take_events() == [(FailedStartApplication, "weather"), (FailedStartApplication, "weather")]

    def test_remove_process(self):
        self.authorize_folder(self.create_folder("weather", startsWithSenna=True))
        self.monitor.check()
        application = self.monitor.get_application("weather")
        self.take_events()

        # the application continues, and it is not watched again by the next check
        assert application.unwatch() == True
        assert self.monitor.check() == True
        assert self.monitor.monitorProcessCount == 0
        assert application.get_state() == APPLICATION_RUNNING
        assert self.take_events() == [(ApplicationUnregistered, "weather")]
        assert self.monitor.remove_process("weather") == False

    def test_crash_and_restart(self):
        self.authorize_folder(self.create_folder("weather", startsWithSenna=True))
        self.monitor.check()
        process = self.monitor.get_process("weather")
        oldPid = process.processPid
        self.take_events()

        assert ProcessTool.kill_process(oldPid) == True
        assert ProcessTool.wait_process(oldPid, process.processIdentity, 30) == True
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationCrashed, "weather"), (ApplicationRestarted, "weather")]
        assert process.processPid != oldPid
        assert process.processIsRunning == True

    def crash_until_the_limit(self):
        """
            method used for wait until the application weather is given up
        """
        def is_given_up():
            self.monitor.check()
            return self.monitor.get_process_state("weather") == PROCESS_ABANDONED

        assert self.wait_until(is_given_up) == True

    def test_restart_limit(self):
        self.monitor.maxProcessRestarts = 1
        path = self.create_folder("weather", FAILING_CODE, startsWithSenna=True)
        self.authorize_folder(path)
        self.crash_until_the_limit()
        limitEvents = [event for event in self.events if isinstance(event, ApplicationRestartLimitReached)]
        assert [event.restartCount for event in limitEvents] == [1]
        assert [event.exitCode for event in self.events if isinstance(event, ApplicationCrashed)] == [APPLICATION_FAILURE_CODE, APPLICATION_FAILURE_CODE]
        assert limitEvents[0].targetApplicationState == APPLICATION_CRASHED

        # the user corrects the files, then authorizes them
        self.change_code(path, WAITING_CODE)
        self.monitor.check()
        assert self.monitor.get_process_state("weather") == PROCESS_ABANDONED
        self.take_events()
        assert self.monitor.authorize_application("weather", self.monitor.get_application("weather").applicationChecksum) == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("weather") == PROCESS_RUNNING
        assert self.take_events() == [(ApplicationAuthorized, "weather"), (ApplicationStarted, "weather")]

    def test_files_changed_before_a_restart(self):
        path = self.create_folder("weather", startsWithSenna=True)
        self.authorize_folder(path)
        self.monitor.check()
        process = self.monitor.get_process("weather")
        self.change_code(path, WAITING_CODE + "# changed")
        self.take_events()

        assert ProcessTool.kill_process(process.processPid) == True
        assert ProcessTool.wait_process(process.processPid, process.processIdentity, 30) == True
        for number in range(3):
            assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationFilesChanged, "weather"), (ApplicationCrashed, "weather"), (ApplicationNotAuthorized, "weather")]
        assert self.monitor.get_process_state("weather") == PROCESS_STOPPED

        # started again after the authorization
        self.authorize_folder(path)
        assert self.monitor.check() == True
        assert self.take_events() == [(ApplicationAuthorized, "weather"), (ApplicationStarted, "weather")]

    def test_normal_end_of_an_application_found_again(self):
        # started by another program of senna: its exit code is unknown
        application = self.create_application("weather")
        assert application.start() == True
        self.wait_log(application, "work")
        assert self.monitor.check() == True
        self.take_events()

        assert application.stop() == True
        assert self.monitor.check() == True
        assert self.monitor.get_process_state("weather") == PROCESS_STOPPED
        assert self.take_events() == [(ApplicationStopped, "weather")]

    def test_other_program(self):
        process = Process(processCommand=[*WAITING_COMMAND, self.id()], readOnly=False)
        self.addCleanup(process.kill)
        assert self.monitor.add_process("server", process) == True
        assert self.monitor.check() == True
        assert process.kill() == True
        assert self.monitor.check() == False
        assert [type(event) for event in self.events] == [ProcessRegistered, ProcessStarted, ProcessCrashed, ProcessRestarted]

    def test_error_on_an_application(self):
        self.create_folder("garden")
        self.create_folder("weather")
        checkApplication = self.monitor.check_application

        def check_with_error(name: str):
            if name == "garden":
                raise ValueError("secret")
            return checkApplication(name)

        self.monitor.check_application = check_with_error
        assert self.monitor.check() == False
        assert [type(event) for event in self.events] == [FailedCheckApplications, ApplicationDiscovered]
        assert self.events[0].subEvent == "garden: ValueError"

    def test_application_forgotten_by_on_event(self):
        for name in ("first", "second", "third"):
            self.authorize_folder(self.create_folder(name))
        self.monitor.check()
        for name in ("first", "second"):
            shutil.rmtree(os.path.join(self.applicationsDirectory, name))
        self.create_folder("other")

        def forget_all(event):
            for name in self.monitor.get_application_names():
                self.monitor.forget_application(name)

        self.monitor.on_event = forget_all
        assert self.monitor.check() == False
        assert self.monitor.get_application_names() == []

        # the application authorized by the check is forgotten before its start
        path = self.create_folder("late", startsWithSenna=True)
        self.monitor.on_event = self.events.append
        self.monitor.check()
        self.authorize_folder(path)
        self.monitor.on_event = lambda event: self.monitor.forget_application("late")
        assert self.monitor.check_application("late") == True
        assert self.monitor.get_application("late") is None

    def test_locked_monitor(self):
        path = self.create_folder("weather")
        self.authorize_folder(path)
        self.monitor.check()
        self.create_folder("garden")
        self.monitor.lock()

        # the known applications are still checked
        assert self.monitor.check() == True
        self.change_code(path, FAILING_CODE)
        assert self.monitor.check() == False
        assert self.take_events() == [(ApplicationFilesChanged, "weather")]
        assert self.monitor.get_application_names() == ["weather"]

        assert self.monitor.find_applications() == []
        assert self.monitor.add_application(self.create_application("other")) == False
        assert self.monitor.authorize_application("weather", ApplicationTool.get_application_checksum(path)) == False
        assert self.monitor.revoke_application_authorization("weather") == False
        for method in (self.monitor.start_application, self.monitor.stop_application, self.monitor.restart_application, self.monitor.remove_process):
            assert method("weather") == False
        assert self.events == []

    def test_start_and_stop(self):
        assert self.monitor.start() == True
        assert self.monitor.stop() == True
        assert [type(event) for event in self.events] == [ApplicationMonitorStarted, ApplicationMonitorStopped]

    def test_event_text_and_log_level(self):
        for event, text, level in [
            (ApplicationDiscovered(targetApplicationName="weather"), "application discovered: weather", "INFO"),
            (ApplicationFilesChanged(targetApplicationName="weather"), "application files changed: weather", "WARNING"),
            (ApplicationCrashed(targetApplicationName="weather", exitCode=3), "application crashed: weather (exit code 3)", "WARNING"),
            (ApplicationCrashed(targetApplicationName="weather"), "application crashed: weather", "WARNING"),
            (ApplicationNotFound(), "application not found", "ERROR"),
            (FailedStartApplication(targetApplicationName="weather", subEvent="reason"), "failed start application: weather (reason)", "ERROR"),
            (ProcessCrashed(subEvent="server", exitCode=2), "process crashed: server (exit code 2)", "WARNING"),
        ]:
            assert self.monitor.get_event_text(event) == text
            assert self.monitor.get_event_log_level(event) == level

    def test_update(self):
        assert self.monitor.update({"applicationsDirectory": "other", "maxProcessRestarts": 2, "unknown": 1}) == True
        assert self.monitor.applicationsDirectory == "other"
        assert self.monitor.maxProcessRestarts == 2
        assert self.monitor.update({"unknown": 1}) == False
        assert self.monitor.update(None) == False
        self.monitor.lock()
        assert self.monitor.update({"applicationsDirectory": "locked"}) == False

    def test_to_dict_and_from_dict(self):
        data = self.monitor.to_dict()
        assert data["applicationsDirectory"] == self.applicationsDirectory
        assert data["maxProcessRestarts"] == MAX_PROCESS_RESTARTS
        loaded = ApplicationMonitor.__init_from_dict__(data)
        assert loaded.applicationsDirectory == self.applicationsDirectory

        other = ApplicationMonitor(readOnly=False)
        assert other.from_dict(data) == True
        assert other.applicationsDirectory == self.applicationsDirectory

        # the class does not change if a data is bad
        for badData in (None, {}, data | {"applicationsDirectory": 1}, data | {"applicationsDirectory": "bad", "maxProcessRestarts": -1}):
            assert other.from_dict(badData) == False
            assert other.applicationsDirectory == self.applicationsDirectory

        self.monitor._applicationsDirectory = 1
        assert self.monitor.to_dict() == {}
        assert ApplicationMonitor().from_dict(data) == False

        with mock.patch.object(ProcessMonitor, "to_dict", return_value=False):
            assert other.to_dict() == {}
        with mock.patch.object(ProcessMonitor, "from_dict", return_value=False):
            assert other.from_dict(data | {"applicationsDirectory": "bad"}) == False
            assert other.applicationsDirectory == self.applicationsDirectory

    def test__str__(self):
        assert f"applicationsDirectory: {self.applicationsDirectory}" in str(self.monitor)
        assert "maxProcessRestarts" in str(self.monitor)
        self.monitor._applicationsDirectory = 1
        assert str(self.monitor) == NOT_CONFORM_TEXT
