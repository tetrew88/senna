"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedAddScenarioActionTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddScenarioActionTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddScenarioActionTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddScenarioActionTag
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "scenarioActionTagsError",
        "event": "failed add scenario action tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add scenario action tag error",
        "classDescription": "class contained all basic information/functinality of a failed add scenario action tag error"
    }
