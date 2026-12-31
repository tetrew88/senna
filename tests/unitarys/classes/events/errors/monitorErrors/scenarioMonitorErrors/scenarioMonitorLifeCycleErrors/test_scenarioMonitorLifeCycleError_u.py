"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.scenarioMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorLifeCycleError
    target = ScenarioMonitorTarget()
    mothers = (MonitorLifeCycleError, ScenarioMonitorError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "scenario monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor life cycle error"
    }
