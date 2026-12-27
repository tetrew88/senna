"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorLockedError
    target = SystemMonitorTarget()
    mothers = (MonitorLockedError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateError",
        "event": "system monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of system monitor locked error",
        "classDescription": "class contained all basic information/functinality of a system monitor locked error"
    }
