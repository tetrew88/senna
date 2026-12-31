"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.scenarioConditionMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_scenarioConditionMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ScenarioConditionMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ScenarioConditionMetadataError
    target = ScenarioConditionTarget()
    mothers = (ClassMetadataError, ScenarioConditionError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "scenarioConditionMetadataError",
        "event": "scenario condition metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of scenario condition metadata error",
        "classDescription": "class contained all basic information/functinality of all scenario condition metadata error of the core"
    }
