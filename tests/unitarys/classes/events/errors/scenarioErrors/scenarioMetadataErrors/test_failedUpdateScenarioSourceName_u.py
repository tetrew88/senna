"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioSourceName
    target = ScenarioTarget()
    mothers = (ScenarioMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "scenarioMetadataError",
        "event": "failed update scenario source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario source name error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario source name error"
    }
