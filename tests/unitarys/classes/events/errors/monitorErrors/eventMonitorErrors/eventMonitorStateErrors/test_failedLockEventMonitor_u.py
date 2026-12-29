"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedLockEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedLockMonitor, EventMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "eventMonitorStateError",
        "event": "failed lock event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock event monitor error"
    }
