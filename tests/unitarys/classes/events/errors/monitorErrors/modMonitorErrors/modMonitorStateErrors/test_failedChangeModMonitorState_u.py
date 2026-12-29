"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeModMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeModMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeModMonitorState
    target = ModMonitorTarget()
    mothers = (FailedChangeMonitorState, ModMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "modMonitorStateError",
        "event": "failed change mod monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change mod monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change mod monitor state error"
    }
