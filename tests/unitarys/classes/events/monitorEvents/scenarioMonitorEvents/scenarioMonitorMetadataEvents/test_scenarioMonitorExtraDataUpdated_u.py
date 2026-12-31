"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorMetadataEvents.scenarioMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorExtraDataUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorExtraDataUpdated, ScenarioMonitorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "scenarioMonitorMetadataEvent",
        "event": "scenario monitor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor extra data updated event"
    }
