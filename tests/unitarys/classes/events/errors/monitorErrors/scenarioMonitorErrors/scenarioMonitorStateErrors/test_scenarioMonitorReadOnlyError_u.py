"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorStateErrors.scenarioMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorReadOnlyError
    target = ScenarioMonitorTarget()
    mothers = (MonitorReadOnlyError, ScenarioMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "scenarioMonitorStateError",
        "event": "scenario monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of scenario monitor read only error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor read only error"
    }
