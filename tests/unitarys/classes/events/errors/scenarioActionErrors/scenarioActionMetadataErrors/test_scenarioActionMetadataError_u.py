"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.scenarioActionMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioActionMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioActionMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioActionMetadataError
    target = ScenarioActionTarget()
    mothers = (ClassMetadataError, ScenarioActionError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioActionMetadataError",
        "event": "scenario action metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario action metadata error",
        "classDescription": "class contained all basic information/functinality of all scenario action metadata error of the core"
    }
