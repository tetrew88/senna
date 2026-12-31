"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionDescriptionUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "scenarioConditionMetadataEvent",
        "event": "scenario condition description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition description updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition description updated event"
    }
