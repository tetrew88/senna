"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorDescriptionUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorDescriptionUpdated, ScenarioMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "scenarioMonitorMetadataEvent",
        "event": "scenario monitor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor description updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor description updated event"
    }
