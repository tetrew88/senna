"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.failedChangeScenarioMonitorState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeScenarioMonitorState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeScenarioMonitorState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeScenarioMonitorState
    target = ScenarioMonitorTarget()
    mothers = (FailedChangeMonitorState, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioMonitorStateError",
        "event": "failed change scenario monitor state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change scenario monitor state error",
        "classDescription": "class contained all basic information/functinality of a failed change scenario monitor state error"
    }
