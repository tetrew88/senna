"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTagRemoved
    target = ScenarioMonitorTarget()
    mothers = (MonitorTagRemoved, ScenarioMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "scenarioMonitorTagsEvent",
        "event": "scenario monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor tag removed event"
    }
