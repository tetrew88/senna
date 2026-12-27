"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorUnlockedError
    target = ProcessMonitorTarget()
    mothers = (MonitorUnlockedError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateError",
        "event": "process monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a process monitor unlocked error"
    }
