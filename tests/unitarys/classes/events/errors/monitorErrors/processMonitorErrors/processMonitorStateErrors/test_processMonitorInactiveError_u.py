"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorInactiveError
    target = ProcessMonitorTarget()
    mothers = (MonitorInactiveError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateError",
        "event": "process monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of process monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a process monitor inactive error"
    }
