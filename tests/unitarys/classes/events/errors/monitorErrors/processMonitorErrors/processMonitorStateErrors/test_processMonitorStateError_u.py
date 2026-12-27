"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessMonitorStateError
    target = ProcessMonitorTarget()
    mothers = (MonitorStateError, ProcessMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "processMonitorStateError",
        "event": "process monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process monitor state error",
        "classDescription": "class contained all basic information/functinality of a process monitor state error"
    }
