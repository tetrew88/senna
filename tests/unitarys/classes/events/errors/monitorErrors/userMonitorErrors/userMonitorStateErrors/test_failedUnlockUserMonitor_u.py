"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedUnlockUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedUnlockMonitor, UserMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateError",
        "event": "failed unlock user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock user monitor error"
    }
