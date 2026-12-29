"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorInactiveError
    target = UserMonitorTarget()
    mothers = (MonitorInactiveError, UserMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateError",
        "event": "user monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a user monitor inactive error"
    }
