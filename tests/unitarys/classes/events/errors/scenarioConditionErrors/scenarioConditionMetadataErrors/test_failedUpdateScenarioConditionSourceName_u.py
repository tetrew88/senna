"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionSourceName
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "scenarioConditionMetadataError",
        "event": "failed update scenario condition source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition source name error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition source name error"
    }
