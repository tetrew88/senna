"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTagsEvent
    target = ScenarioMonitorTarget()
    mothers = (MonitorTagsEvent, ScenarioMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioMonitorTagsEvent",
        "event": "scenario monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor tags event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor tags event"
    }
