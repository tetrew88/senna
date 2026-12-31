"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioMetadataErrors.failedUpdateScenarioExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioExtraData
    target = ScenarioTarget()
    mothers = (ScenarioMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "scenarioMetadataError",
        "event": "failed update scenario extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario extra data error"
    }
