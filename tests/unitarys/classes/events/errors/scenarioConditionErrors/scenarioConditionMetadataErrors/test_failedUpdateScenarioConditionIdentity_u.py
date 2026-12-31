"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionIdentity
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "scenarioConditionMetadataError",
        "event": "failed update scenario condition identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition identity error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition identity error"
    }
