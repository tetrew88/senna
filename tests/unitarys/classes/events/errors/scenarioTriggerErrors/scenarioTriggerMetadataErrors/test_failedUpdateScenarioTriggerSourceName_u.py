"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerSourceName
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "scenarioTriggerMetadataError",
        "event": "failed update scenario trigger source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger source name error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger source name error"
    }
