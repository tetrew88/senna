"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedAddScenarioConditionTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioConditionTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioConditionTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioConditionTag
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "scenarioConditionTagsError",
        "event": "failed add scenario condition tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario condition tag error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario condition tag error"
    }
