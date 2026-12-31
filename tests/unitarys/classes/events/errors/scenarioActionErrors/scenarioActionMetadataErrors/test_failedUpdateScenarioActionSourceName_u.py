"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionSourceName
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "scenarioActionMetadataError",
        "event": "failed update scenario action source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action source name error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action source name error"
    }
