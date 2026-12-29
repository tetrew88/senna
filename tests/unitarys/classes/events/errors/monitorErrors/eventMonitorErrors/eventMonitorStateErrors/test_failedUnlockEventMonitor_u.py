"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedUnlockEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedUnlockMonitor, EventMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "eventMonitorStateError",
        "event": "failed unlock event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock event monitor error"
    }
