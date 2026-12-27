"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorActiveError
    target = SystemMonitorTarget()
    mothers = (MonitorActiveError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateError",
        "event": "system monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of system monitor active error",
        "classDescription": "class contained all basic information/functinality of a system monitor active error"
    }
