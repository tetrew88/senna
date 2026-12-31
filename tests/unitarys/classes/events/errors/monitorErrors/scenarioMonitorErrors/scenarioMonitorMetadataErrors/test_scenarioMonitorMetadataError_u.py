"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.scenarioMonitorErrors.scenarioMonitorMetadataErrors.scenarioMonitorMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorMetadataError
    target = ScenarioMonitorTarget()
    mothers = (MonitorMetadataError, ScenarioMonitorError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioMonitorMetadataError",
        "event": "scenario monitor metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario monitor metadata error",
        "classDescription": "class contained all basic information/functinality of a scenario monitor metadata error"
    }
