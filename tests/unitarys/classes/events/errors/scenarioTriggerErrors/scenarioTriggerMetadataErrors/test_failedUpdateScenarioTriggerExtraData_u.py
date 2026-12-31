"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioTriggerErrors.scenarioTriggerMetadataErrors.failedUpdateScenarioTriggerExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTriggerExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTriggerExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTriggerExtraData
    target = ScenarioTriggerTarget()
    mothers = (ScenarioTriggerMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "scenarioTriggerMetadataError",
        "event": "failed update scenario trigger extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario trigger extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario trigger extra data error"
    }
