"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerIdentity
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "scenarioTriggerMetadataError",
        "event": "failed update scenario trigger identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger identity error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger identity error"
    }
