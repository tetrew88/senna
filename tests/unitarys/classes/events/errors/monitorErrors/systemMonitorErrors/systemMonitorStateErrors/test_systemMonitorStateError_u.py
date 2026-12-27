"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorStateError
    target = SystemMonitorTarget()
    mothers = (MonitorStateError, SystemMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemMonitorStateError",
        "event": "system monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system monitor state error",
        "classDescription": "class contained all basic information/functinality of a system monitor state error"
    }
