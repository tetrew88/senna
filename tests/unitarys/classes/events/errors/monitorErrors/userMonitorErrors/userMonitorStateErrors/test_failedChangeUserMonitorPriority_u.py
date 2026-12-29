"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserMonitorPriority
    target = UserMonitorTarget()
    mothers = (FailedChangeMonitorPriority, UserMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "userMonitorStateError",
        "event": "failed change user monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change user monitor priority error"
    }
