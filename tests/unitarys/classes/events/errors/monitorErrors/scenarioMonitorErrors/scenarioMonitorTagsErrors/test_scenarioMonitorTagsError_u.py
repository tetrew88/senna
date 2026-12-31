"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorTagsErrors.scenarioMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTagsError
    target = ScenarioMonitorTarget()
    mothers = (MonitorTagsError, ScenarioMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioMonitorTagsError",
        "event": "scenario monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor tags error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor tags error"
    }
