"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionMetadataErrors.failedUpdateScenarioConditionExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionExtraData
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "scenarioConditionMetadataError",
        "event": "failed update scenario condition extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition extra data error"
    }
