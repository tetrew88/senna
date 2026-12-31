"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedRemoveScenarioTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveScenarioTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveScenarioTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveScenarioTag
    target = ScenarioTarget()
    mothers = (ScenarioTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "scenarioTagsError",
        "event": "failed remove scenario tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove scenario tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove scenario tag error"
    }
