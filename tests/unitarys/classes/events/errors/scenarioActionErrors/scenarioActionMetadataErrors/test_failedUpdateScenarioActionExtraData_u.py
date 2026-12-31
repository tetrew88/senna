"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionMetadataErrors.failedUpdateScenarioActionExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioActionExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioActionExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioActionExtraData
    target = ScenarioActionTarget()
    mothers = (ScenarioActionMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "scenarioActionMetadataError",
        "event": "failed update scenario action extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario action extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario action extra data error"
    }
