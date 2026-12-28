"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.utils.processes.mainProcess import *

class Test_mainProcess_u(unittest.TestCase):
    """
        testing class of the MainProcess

            attribute:
                mainProcess: class to test

            test list:
                class conformity
                creation
                readOnly properties
                __init_from_dict__, __init_from_json__, __init_from_bytes__
                refresh
                update
    """

    def setUp(self):
        self.mainProcess = MainProcess(id=1, readOnly=False, description="testDescription", tags=["testTag"], priority=2)

    def test_class_conformity(self):
        assert isinstance(self.mainProcess, MainProcess)
        assert isinstance(self.mainProcess, Process)
        assert isinstance(self.mainProcess, SennaProcess)
        assert self.mainProcess.classType == "MainProcess"
        assert self.mainProcess.className == "MainProcess"
        assert self.mainProcess.isConform == True

    def test_creation(self):
        assert self.mainProcess.processPid == ProcessTool.get_current_process_pid()
        assert self.mainProcess.processIsRunning == True
        assert self.mainProcess.processIsProtected == True
        assert self.mainProcess.processCommand == []
        assert self.mainProcess.processDirectory == ProcessTool.get_process_directory(self.mainProcess.processPid)
        assert self.mainProcess.processProcessorUsage == -1.0
        assert self.mainProcess.processPid in ProcessTool.find_senna_processes()

        # senna can be started by the system, or by another program of senna
        for starterName in ["", "homeAutomationSystem"]:
            with mock.patch.object(ProcessTool, "get_senna_process_starter", return_value=starterName):
                assert MainProcess().sennaProcessStarterName == starterName

        assert MainProcess().readOnly == True
        assert MainProcess(includeProcessorUsage=True).processProcessorUsage >= 0.0

        with self.assertRaises(TypeError):
            MainProcess(includeProcessorUsage="bad")

    def test_readOnly_properties(self):
        for attrName, value in [("processPid", 1), ("processCommand", ["python"]), ("processDirectory", "other")]:
            with self.assertRaises(PermissionError):
                setattr(self.mainProcess, attrName, value)

    def test__init_from__(self):
        # the informations of an older program are kept
        data = self.mainProcess.to_dict() | {"processPid": 42, "processIdentity": "old identity"}
        created = MainProcess.__init_from_dict__(data)
        assert isinstance(created, MainProcess)
        assert created.processPid == 42

        assert MainProcess.__init_from_json__(self.mainProcess.to_json()) == self.mainProcess
        assert MainProcess.__init_from_bytes__(self.mainProcess.to_bytes()) == self.mainProcess

        for method in [MainProcess.__init_from_dict__, MainProcess.__init_from_json__, MainProcess.__init_from_bytes__]:
            with self.assertRaises(TypeError):
                method(False)
        with self.assertRaises(KeyError):
            MainProcess.__init_from_dict__({"processPid": 42})

    def test_refresh(self):
        # loaded from an older program: the refresh gives the current one
        created = MainProcess.__init_from_dict__(self.mainProcess.to_dict() | {"processPid": 42, "processIdentity": "old identity", "processName": "old"})
        assert created.refresh() == True
        assert created.processPid == ProcessTool.get_current_process_pid()
        assert created.processIdentity == self.mainProcess.processIdentity
        assert created.processName == self.mainProcess.processName

        created.lock()
        assert created.refresh() == False

    def test_update(self):
        assert self.mainProcess.update({"includeProcessorUsage": True, "description": "updated", "processPid": 42}) == True
        assert self.mainProcess.includeProcessorUsage == True
        assert self.mainProcess.description == "updated"
        assert self.mainProcess.processPid == ProcessTool.get_current_process_pid()

        assert self.mainProcess.update({"processPid": 42}) == False
        assert self.mainProcess.update("bad") == False
        self.mainProcess.lock()
        assert self.mainProcess.update({"includeProcessorUsage": False}) == False