"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorReadOnlyError
    target = ProcessMonitorTarget()
    mothers = (MonitorReadOnlyError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateError",
        "event": "process monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of process monitor read only error",
        "classDescription": "class contained all basic information/functinality of a process monitor read only error"
    }
