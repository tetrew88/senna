"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.scenarioMonitorEvents.scenarioMonitorTagsEvents.scenarioMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMonitorTagAdded
    target = ScenarioMonitorTarget()
    mothers = (MonitorTagAdded, ScenarioMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "scenarioMonitorTagsEvent",
        "event": "scenario monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a scenario monitor tag added event"
    }
