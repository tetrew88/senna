"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.userMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStateError
    target = UserMonitorTarget()
    mothers = (MonitorStateError, UserMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userMonitorStateError",
        "event": "user monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of user monitor state error",
        "classDescription": "class contained all basic information/functinality of a user monitor state error"
    }
