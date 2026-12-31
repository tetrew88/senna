"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTagsUpdated
    target = ScenarioMonitorTarget()
    mothers = (MonitorTagsUpdated, ScenarioMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "scenarioMonitorTagsEvent",
        "event": "scenario monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor tags updated event"
    }
