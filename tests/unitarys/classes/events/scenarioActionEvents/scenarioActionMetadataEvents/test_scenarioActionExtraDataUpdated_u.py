"""extra import"""
import unittest

"""core imports"""
from classes.events.scenarioActionEvents.scenarioActionMetadataEvents.scenarioActionExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionExtraDataUpdated
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "scenarioActionMetadataEvent",
        "event": "scenario action extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of scenario action extra data updated event",
        "classDescription": "class contained all basic information/functinality of a scenario action extra data updated event"
    }
