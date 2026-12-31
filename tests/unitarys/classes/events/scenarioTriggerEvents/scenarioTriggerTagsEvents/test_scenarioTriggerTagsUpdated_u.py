"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioTriggerEvents.scenarioTriggerTagsEvents.scenarioTriggerTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerTagsUpdated
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "scenarioTriggerTagsEvent",
        "event": "scenario trigger tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario trigger tags updated event",
        "classDescription": "class contained all basic information/functinality of a scenario trigger tags updated event"
    }
