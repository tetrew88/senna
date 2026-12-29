"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedLockUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedLockMonitor, UserMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateError",
        "event": "failed lock user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock user monitor error"
    }
