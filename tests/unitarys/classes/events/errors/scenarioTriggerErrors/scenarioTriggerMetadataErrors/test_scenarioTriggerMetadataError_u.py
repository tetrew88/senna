"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.scenarioTriggerMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioTriggerMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioTriggerMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioTriggerMetadataError
    target = ScenarioTriggerTarget()
    mothers = (ClassMetadataError, ScenarioTriggerError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioTriggerMetadataError",
        "event": "scenario trigger metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario trigger metadata error",
        "classDescription": "class contained all basic information/functinality of all scenario trigger metadata error of the core"
    }
