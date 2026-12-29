"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedUnlockModMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockModMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockModMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockModMonitor
    target = ModMonitorTarget()
    mothers = (FailedUnlockMonitor, ModMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "modMonitorStateError",
        "event": "failed unlock mod monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock mod monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock mod monitor error"
    }
