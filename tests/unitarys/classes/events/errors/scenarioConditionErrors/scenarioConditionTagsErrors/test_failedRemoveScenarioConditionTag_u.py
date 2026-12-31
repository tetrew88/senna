"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioConditionErrors.scenarioConditionTagsErrors.failedRemoveScenarioConditionTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioConditionTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioConditionTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioConditionTag
    target = ScenarioConditionTarget()
    mothers = (ScenarioConditionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "scenarioConditionTagsError",
        "event": "failed remove scenario condition tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario condition tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario condition tag error"
    }
