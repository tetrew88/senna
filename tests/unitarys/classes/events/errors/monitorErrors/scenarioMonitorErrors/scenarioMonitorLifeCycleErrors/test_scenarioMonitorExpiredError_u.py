"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorLifeCycleErrors.scenarioMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorExpiredError
    target = ScenarioMonitorTarget()
    mothers = (MonitorExpiredError, ScenarioMonitorLifeCycleError)
    defaultValues = {
        "eventType": "scenarioMonitorLifeCycleError",
        "event": "scenario monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of scenario monitor expired error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor expired error"
    }
