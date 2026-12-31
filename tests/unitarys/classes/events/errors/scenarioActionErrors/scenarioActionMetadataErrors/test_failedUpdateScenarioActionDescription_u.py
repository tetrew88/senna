"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionDescription
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "scenarioActionMetadataError",
        "event": "failed update scenario action description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action description error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action description error"
    }
