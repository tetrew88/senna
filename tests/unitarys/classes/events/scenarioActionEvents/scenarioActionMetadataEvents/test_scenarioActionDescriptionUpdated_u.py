"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionDescriptionUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "scenarioActionMetadataEvent",
        "event": "scenario action description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action description updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action description updated event"
    }
