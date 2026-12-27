"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.systemMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMonitorPriorityError
    target = SystemMonitorTarget()
    mothers = (MonitorPriorityError, SystemMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "systemMonitorStateError",
        "event": "system monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of system monitor priority error",
        "classDescription": "class contained all basic information/functinality of a system monitor priority error"
    }
