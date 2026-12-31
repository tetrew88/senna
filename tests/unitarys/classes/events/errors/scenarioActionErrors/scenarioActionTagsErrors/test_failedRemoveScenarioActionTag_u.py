"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioActionErrors.scenarioActionTagsErrors.failedRemoveScenarioActionTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioActionTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioActionTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioActionTag
    target = ScenarioActionTarget()
    mothers = (ScenarioActionTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "scenarioActionTagsError",
        "event": "failed remove scenario action tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario action tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario action tag error"
    }
