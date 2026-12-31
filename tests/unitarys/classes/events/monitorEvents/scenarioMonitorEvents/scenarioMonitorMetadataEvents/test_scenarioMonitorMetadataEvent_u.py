"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorMetadataEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorMetadataEvent, ScenarioMonitorEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioMonitorMetadataEvent",
        "event": "scenario monitor metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor metadata event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor metadata event"
    }
