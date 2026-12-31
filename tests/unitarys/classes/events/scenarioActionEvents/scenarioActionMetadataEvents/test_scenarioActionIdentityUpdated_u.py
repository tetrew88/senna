"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionIdentityUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "scenarioActionMetadataEvent",
        "event": "scenario action identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action identity updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action identity updated event"
    }
