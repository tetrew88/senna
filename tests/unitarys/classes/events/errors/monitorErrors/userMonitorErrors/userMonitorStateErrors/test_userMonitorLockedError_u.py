"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorLockedError
    target = UserMonitorTarget()
    mothers = (MonitorLockedError, UserMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "userMonitorStateError",
        "event": "user monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of user monitor locked error",
        "classDescription": "class contained all basic information/functinality of a user monitor locked error"
    }
