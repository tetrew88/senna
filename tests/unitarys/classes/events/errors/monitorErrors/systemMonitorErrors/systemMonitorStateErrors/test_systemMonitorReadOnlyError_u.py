"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorReadOnlyError
    target = SystemMonitorTarget()
    mothers = (MonitorReadOnlyError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateError",
        "event": "system monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system monitor read only error",
        "classDescription": "class contained all basic information/functinality of a system monitor read only error"
    }
