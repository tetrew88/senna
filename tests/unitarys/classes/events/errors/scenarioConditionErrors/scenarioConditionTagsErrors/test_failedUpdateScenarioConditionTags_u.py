"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedUpdateScenarioConditionTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioConditionTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioConditionTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioConditionTags
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "scenarioConditionTagsError",
        "event": "failed update scenario condition tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario condition tags error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario condition tags error"
    }
