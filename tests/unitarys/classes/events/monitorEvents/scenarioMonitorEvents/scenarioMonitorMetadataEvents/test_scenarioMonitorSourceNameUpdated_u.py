"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorSourceNameUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorSourceNameUpdated, ScenarioMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "scenarioMonitorMetadataEvent",
        "event": "scenario monitor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor source name updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor source name updated event"
    }
