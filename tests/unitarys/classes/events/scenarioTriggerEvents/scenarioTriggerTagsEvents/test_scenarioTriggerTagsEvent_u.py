"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTagsEvent
    target = ScenarioTriggerTarget()
    mothers = (ClassTagsEvent, ScenarioTriggerEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "scenarioTriggerTagsEvent",
        "event": "scenario trigger tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger tags event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger tags event"
    }
