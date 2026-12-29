"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorUnlockedError
    target = UserMonitorTarget()
    mothers = (MonitorUnlockedError, UserMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "userMonitorStateError",
        "event": "user monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of user monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a user monitor unlocked error"
    }
