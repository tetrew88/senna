"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioConditionEvents.scenarioConditionMetadataEvents.scenarioConditionIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionIdentityUpdated
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "scenarioConditionMetadataEvent",
        "event": "scenario condition identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario condition identity updated event",
        "classDescription": "class contained all basic information/functinality of a scenario condition identity updated event"
    }
