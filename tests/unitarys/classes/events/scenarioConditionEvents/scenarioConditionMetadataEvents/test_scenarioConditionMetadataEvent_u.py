"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionMetadataEvent
    target = ScenarioConditionTarget()
    mothers = (ClassMetadataEvent, ScenarioConditionEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioConditionMetadataEvent",
        "event": "scenario condition metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition metadata event",
        "classDescription": "class contained all basic information/functinality of a scenario condition metadata event"
    }
