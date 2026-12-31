"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorActiveError
    target = ScenarioMonitorTarget()
    mothers = (MonitorActiveError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of scenario monitor active error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor active error"
    }
