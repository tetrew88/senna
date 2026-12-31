"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorOperationErrors.scenarioMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorOperationError
    target = ScenarioMonitorTarget()
    mothers = (MonitorOperationError, ScenarioMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "scenarioMonitorOperationError",
        "event": "scenario monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor operation error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor operation error"
    }
