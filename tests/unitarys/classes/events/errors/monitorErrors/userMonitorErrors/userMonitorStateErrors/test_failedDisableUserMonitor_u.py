"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedDisableUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedDisableMonitor, UserMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateError",
        "event": "failed disable user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable user monitor error"
    }
