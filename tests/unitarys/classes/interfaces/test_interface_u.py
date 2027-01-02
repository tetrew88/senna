"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.interfaces.interface import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testInterfaces import *

class Test_interface_u(InterfacesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the Interface

            heritage:
                InterfacesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                commands
                enable and disable
                enable refused
                disable refused
                restart
                start with the system
                locked
                events
                spare interface
                from_dict
    """

    coreClass = Interface

    def setUp(self):
        InterfacesTests.setUp(self)
        self.instance = Interface(interfaceName="tests", interfaceSystemName="homeAutomationEngine", interfaceDirectory=self.directory, interfaceLauncherPath="launcher.py", interfaceStartsWithSystem=False, interfaceIsSpared=False, id=1, readOnly=False)

    def test_creation(self):
        interface = Interface()
        assert (interface.isConform, interface.interfaceState, interface.is_open(), interface.get_process()) == (True, INTERFACE_CLOSED, False, None)
        assert "interfaceState: closed" in str(self.instance) and "interfaceSystemName: homeAutomationEngine" in str(self.instance)
        with self.assertRaises(PermissionError):
            self.instance.interfaceState = INTERFACE_OPEN
        self.instance._interfaceName = 1
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        for name in ["interfaceName", "interfaceSystemName", "interfaceDirectory", "interfaceLauncherPath", "interfaceStartsWithSystem", "interfaceIsSpared"]:
            value = True if name in ("interfaceStartsWithSystem", "interfaceIsSpared") else "new"
            setattr(self.instance, name, value)
            assert getattr(self.instance, name) == getattr(Interface(**{name: value}), name) == value
            with self.assertRaises(TypeError):
                setattr(self.instance, name, 1)
            with self.assertRaises(TypeError):
                Interface(**{name: 1})
        self.instance.lock()
        with self.assertRaises(PermissionError):
            self.instance.interfaceName = "b"

    def test_commands(self):
        assert self.instance.get_interface_command() == [ProcessTool.get_python_path(), "launcher.py", self.directory]
        assert (Interface().get_interface_command(), self.instance.get_spare_command()) == ([], [])
        assert self.instance.get_data_path("a.txt") == os.path.join(self.directory, "data", "a.txt")
        assert self.instance.get_basic_directory() == os.path.join(os.path.expanduser("~"), ".senna", "tests")
        # without folder, one is chosen
        with mock.patch.object(Interface, "get_user_path", side_effect=lambda name: os.path.join(self.directory, name)):
            interface = Interface(interfaceName="web", readOnly=False)
            assert interface.prepare_directory() == True
        assert interface.interfaceDirectory == os.path.join(self.directory, "web")
        assert os.path.isdir(os.path.join(self.directory, "web", "data")) == True

    def test_enable(self):
        interface = self.create_interface()
        assert (interface.enable(), interface.is_enabled(), interface.is_open(), interface.interfaceState) == (True, True, True, INTERFACE_OPEN)
        self.wait_opened(interface)
        assert interface.get_process().processIsRunning == True
        assert (interface.disable(), interface.is_enabled(), interface.interfaceState) == (True, False, INTERFACE_CLOSED)
        assert self.get_events_names() == ["InterfaceOpened", "InterfaceClosed"]
        assert [event.targetInterfaceState for event in self.receivedEvents] == ["open", "closed"]

    def test_enable_refused(self):
        interface = self.create_interface()
        assert (interface.enable(), interface.enable()) == (True, False)
        assert self.receivedEvents[-1].subEvent == INTERFACE_ALREADY_ENABLED
        empty = self.create_interface(interfaceLauncherPath="")
        assert (empty.enable(), self.receivedEvents[-1].subEvent) == (False, INTERFACE_NO_LAUNCHER)
        with mock.patch.object(Interface, "open_program", return_value=False):
            other = self.create_interface()
            assert (other.enable(), self.receivedEvents[-1].subEvent) == (False, INTERFACE_NOT_STARTED)
        assert self.get_events_names() == ["InterfaceOpened"] + ["FailedOpenInterface"] * 3

    def test_disable_refused(self):
        interface = self.create_interface()
        assert (interface.disable(), self.receivedEvents[-1].subEvent) == (False, INTERFACE_NOT_ENABLED)
        assert interface.enable() == True
        with mock.patch.object(InterfaceMonitor, "stop_process", return_value=False):
            assert (interface.disable(0.1), self.receivedEvents[-1].subEvent) == (False, INTERFACE_STILL_RUNNING)
        # it is always watched
        assert interface.get_interface_monitor().monitorIsRunning == True

    def test_restart(self):
        interface = self.create_interface()
        assert interface.restart() == True
        pid = interface.get_process().processPid
        assert (interface.restart(), interface.get_process().processPid != pid) == (True, True)
        assert self.get_events_names() == ["InterfaceOpened", "InterfaceClosed", "InterfaceOpened"]

    def test_start_with_system(self):
        interface = self.create_interface(interfaceStartsWithSystem=False)
        assert interface.start_with_system() == False
        interface.interfaceStartsWithSystem = True
        assert interface.start_with_system() == interface.start_with_system() == True
        assert self.get_events_names() == ["InterfaceOpened"]

    def test_locked(self):
        interface = self.create_interface(readOnly=True)
        assert interface.enable() == interface.disable() == interface.restart() == False
        assert self.receivedEvents == []

    def test_events(self):
        interface = self.create_interface()
        assert interface.emit_interface_event("crashed", exitCode=3) == True
        assert (self.receivedEvents[0].exitCode, self.receivedEvents[0].targetInterfaceName) == (3, "tests")

        # an error of the system is not the one of the interface
        def on_event(event):
            raise RuntimeError("error of the system")

        interface.on_event = on_event
        assert interface.emit_interface_event("restarted") == False
        assert Interface.on_event(interface, None) is None

    def test_spare_interface(self):
        interface = self.create_interface(CRASHING_LAUNCHER)
        interface.get_spare_command = lambda: [ProcessTool.get_python_path(), self.create_launcher(WAITING_LAUNCHER, "spare"), interface.interfaceDirectory]
        assert interface.enable() == True
        assert self.wait_for(lambda: interface.interfaceState == INTERFACE_SPARED) == True
        assert self.wait_for(lambda: "SpareInterfaceOpened" in self.get_events_names()) == True
        names = self.get_events_names()
        assert names[0] == "InterfaceOpened" and names[-2:] == ["InterfaceRestartLimitReached", "SpareInterfaceOpened"]
        assert {"InterfaceCrashed", "InterfaceRestarted"} <= set(names)
        assert (interface.is_open(), interface.is_enabled(), interface.disable()) == (True, True, True)

    def test_from_dict(self):
        other = Interface(readOnly=False)
        content = str(other)
        for data in [{}, None, self.instance.to_dict() | {"interfaceIsSpared": 1}, self.instance.to_dict() | {"priority": 50}]:
            assert other.from_dict(data) == False
            assert str(other) == content
        assert other.from_dict(self.instance.to_dict()) == True
        assert other == self.instance
        assert other.update({"interfaceName": "b", "description": "c"}) == True
        assert other.update({"unknown": 1}) == False
