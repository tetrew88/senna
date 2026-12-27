"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedLockSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedLockMonitor, SystemMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "systemMonitorStateError",
        "event": "failed lock system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock system monitor error"
    }
