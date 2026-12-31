"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorInactiveError
    target = ScenarioMonitorTarget()
    mothers = (MonitorInactiveError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor inactive error"
    }
