"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMetadataEvent
    target = ScenarioTarget()
    mothers = (ClassMetadataEvent, ScenarioEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioMetadataEvent",
        "event": "scenario metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario metadata event",
        "classDescription": "class contained all basic information/functinality of a scenario metadata event"
    }
