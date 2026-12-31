"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionDescription
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "scenarioConditionMetadataError",
        "event": "failed update scenario condition description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition description error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition description error"
    }
