"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioIdentityUpdated
    target = ScenarioTarget()
    mothers = (ScenarioMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "scenarioMetadataEvent",
        "event": "scenario identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario identity updated event",
        "classDescription": "class contained all basic information/functinality of a scenario identity updated event"
    }
