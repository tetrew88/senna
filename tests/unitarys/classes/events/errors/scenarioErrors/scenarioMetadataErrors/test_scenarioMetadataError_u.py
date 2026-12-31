"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.scenarioMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioMetadataError
    target = ScenarioTarget()
    mothers = (ClassMetadataError, ScenarioError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioMetadataError",
        "event": "scenario metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario metadata error",
        "classDescription": "class contained all basic information/functinality of all scenario metadata error of the core"
    }
