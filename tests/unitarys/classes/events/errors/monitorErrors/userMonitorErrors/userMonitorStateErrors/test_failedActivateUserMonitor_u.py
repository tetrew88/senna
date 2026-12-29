"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedActivateUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedActivateMonitor, UserMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateError",
        "event": "failed activate user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate user monitor error"
    }
