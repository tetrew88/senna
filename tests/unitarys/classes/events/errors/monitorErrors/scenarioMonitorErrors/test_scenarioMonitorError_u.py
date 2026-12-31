"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorError
    target = ScenarioMonitorTarget()
    mothers = (ScenarioMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "scenarioMonitorError",
        "event": "scenario monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor error",
        "classDescription": "class contained all basic information/functinality of all scenario monitor error of the core"
    }
