"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioDescription
    target = ScenarioTarget()
    mothers = (ScenarioMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "scenarioMetadataError",
        "event": "failed update scenario description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario description error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario description error"
    }
