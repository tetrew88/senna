"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedAddScenarioTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioTag
    target = ScenarioTarget()
    mothers = (ScenarioTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "scenarioTagsError",
        "event": "failed add scenario tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario tag error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario tag error"
    }
