"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorStateErrors.failedChangeSystemMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeSystemMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeSystemMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeSystemMonitorState
    target = SystemMonitorTarget()
    mothers = (FailedChangeMonitorState, SystemMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "systemMonitorStateError",
        "event": "failed change system monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change system monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change system monitor state error"
    }
