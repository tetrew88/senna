"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioDescriptionUpdated
    target = ScenarioTarget()
    mothers = (ScenarioMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "scenarioMetadataEvent",
        "event": "scenario description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario description updated event",
        "classDescription": "class contained all basic information/functinality of a scenario description updated event"
    }
