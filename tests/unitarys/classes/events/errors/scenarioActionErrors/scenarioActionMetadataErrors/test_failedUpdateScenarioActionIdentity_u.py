"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionIdentity
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "scenarioActionMetadataError",
        "event": "failed update scenario action identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action identity error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action identity error"
    }
