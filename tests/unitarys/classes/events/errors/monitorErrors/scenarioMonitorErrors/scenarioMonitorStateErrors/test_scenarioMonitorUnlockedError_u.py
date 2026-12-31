"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorUnlockedError
    target = ScenarioMonitorTarget()
    mothers = (MonitorUnlockedError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor unlocked error"
    }
