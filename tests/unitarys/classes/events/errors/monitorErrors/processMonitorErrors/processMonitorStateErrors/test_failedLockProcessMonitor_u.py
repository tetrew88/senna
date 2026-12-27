"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedLockProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedLockMonitor, ProcessMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "processMonitorStateError",
        "event": "failed lock process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock process monitor error"
    }
