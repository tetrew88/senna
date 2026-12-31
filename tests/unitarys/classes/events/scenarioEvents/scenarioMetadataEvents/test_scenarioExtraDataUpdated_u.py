"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioEvents.scenarioMetadataEvents.scenarioExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioExtraDataUpdated
    target = ScenarioTarget()
    mothers = (ScenarioMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "scenarioMetadataEvent",
        "event": "scenario extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario extra data updated event",
        "classDescription": "class contained all basic information/functinality of a scenario extra data updated event"
    }
