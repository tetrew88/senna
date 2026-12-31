"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioIdentity
    target = ScenarioTarget()
    mothers = (ScenarioMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "scenarioMetadataError",
        "event": "failed update scenario identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario identity error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario identity error"
    }
