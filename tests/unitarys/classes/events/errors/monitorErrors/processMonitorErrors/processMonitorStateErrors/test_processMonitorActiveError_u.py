"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorActiveError
    target = ProcessMonitorTarget()
    mothers = (MonitorActiveError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateError",
        "event": "process monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process monitor active error",
        "classDescription": "class contained all basic information/functinality of a process monitor active error"
    }
