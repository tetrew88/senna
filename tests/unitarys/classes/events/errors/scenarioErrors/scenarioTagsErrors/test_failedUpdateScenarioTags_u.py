"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.scenarioErrors.scenarioTagsErrors.failedUpdateScenarioTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateScenarioTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateScenarioTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateScenarioTags
    target = ScenarioTarget()
    mothers = (ScenarioTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "scenarioTagsError",
        "event": "failed update scenario tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update scenario tags error",
        "classDescription": "class contained all basic information/functinality of a failed update scenario tags error"
    }
