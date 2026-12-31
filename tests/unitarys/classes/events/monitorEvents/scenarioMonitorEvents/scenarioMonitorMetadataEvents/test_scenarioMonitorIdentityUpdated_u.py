"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorIdentityUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorIdentityUpdated, ScenarioMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "scenarioMonitorMetadataEvent",
        "event": "scenario monitor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor identity updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor identity updated event"
    }
