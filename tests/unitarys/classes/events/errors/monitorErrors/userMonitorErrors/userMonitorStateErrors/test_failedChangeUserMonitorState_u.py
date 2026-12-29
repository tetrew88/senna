"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStateErrors.failedChangeUserMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeUserMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeUserMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeUserMonitorState
    target = UserMonitorTarget()
    mothers = (FailedChangeMonitorState, UserMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "userMonitorStateError",
        "event": "failed change user monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change user monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change user monitor state error"
    }
