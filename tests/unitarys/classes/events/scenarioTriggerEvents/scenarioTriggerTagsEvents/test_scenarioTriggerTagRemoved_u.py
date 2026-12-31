"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTagRemoved
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "scenarioTriggerTagsEvent",
        "event": "scenario trigger tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger tag removed event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger tag removed event"
    }
