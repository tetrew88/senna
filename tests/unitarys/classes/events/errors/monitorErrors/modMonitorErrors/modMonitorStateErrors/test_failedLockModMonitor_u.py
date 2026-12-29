"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedLockModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockModMonitor
    target = ModMonitorTarget()
    mothers = (FailedLockMonitor, ModMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "modMonitorStateError",
        "event": "failed lock mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock mod monitor error"
    }
