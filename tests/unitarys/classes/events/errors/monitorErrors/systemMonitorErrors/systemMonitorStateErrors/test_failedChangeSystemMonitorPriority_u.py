"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemMonitorPriority
    target = SystemMonitorTarget()
    mothers = (FailedChangeMonitorPriority, SystemMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "systemMonitorStateError",
        "event": "failed change system monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change system monitor priority error"
    }
