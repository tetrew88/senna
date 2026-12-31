"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerDescription
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "scenarioTriggerMetadataError",
        "event": "failed update scenario trigger description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger description error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger description error"
    }
