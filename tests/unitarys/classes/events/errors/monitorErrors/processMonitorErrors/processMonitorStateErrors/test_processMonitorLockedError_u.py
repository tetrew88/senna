"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorLockedError
    target = ProcessMonitorTarget()
    mothers = (MonitorLockedError, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateError",
        "event": "process monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of process monitor locked error",
        "classDescription": "class contained all basic information/functinality of a process monitor locked error"
    }
