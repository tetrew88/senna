"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStorageErrors.processMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStorageError
    target = ProcessMonitorTarget()
    mothers = (MonitorStorageError, ProcessMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processMonitorStorageError",
        "event": "process monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process monitor storage error",
        "classDescription": "class contained all basic information/functinality of a process monitor storage error"
    }
