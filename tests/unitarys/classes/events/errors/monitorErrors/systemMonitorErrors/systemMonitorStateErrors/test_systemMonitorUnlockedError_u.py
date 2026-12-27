"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorUnlockedError
    target = SystemMonitorTarget()
    mothers = (MonitorUnlockedError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateError",
        "event": "system monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a system monitor unlocked error"
    }
