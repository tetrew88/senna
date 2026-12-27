"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedUnlockProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedUnlockMonitor, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "processMonitorStateError",
        "event": "failed unlock process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock process monitor error"
    }
