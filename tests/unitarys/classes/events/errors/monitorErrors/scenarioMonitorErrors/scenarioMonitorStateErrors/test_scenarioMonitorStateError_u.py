"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorStateError
    target = ScenarioMonitorTarget()
    mothers = (MonitorStateError, ScenarioMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor state error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor state error"
    }
