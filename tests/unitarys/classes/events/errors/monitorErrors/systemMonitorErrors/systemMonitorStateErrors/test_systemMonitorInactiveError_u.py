"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorInactiveError
    target = SystemMonitorTarget()
    mothers = (MonitorInactiveError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateError",
        "event": "system monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a system monitor inactive error"
    }
