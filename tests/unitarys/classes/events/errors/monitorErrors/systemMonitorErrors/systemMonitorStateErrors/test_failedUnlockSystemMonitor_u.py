"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedUnlockSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedUnlockMonitor, SystemMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "systemMonitorStateError",
        "event": "failed unlock system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock system monitor error"
    }
